from flask import Flask, jsonify, request
from flask_cors import CORS
from collections import defaultdict
from optimization import optimize_diet
import random

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

def calculate_target_calories(cinsiyet: str, yas: int, kilo: float, boy: float, activity_factor: float = 1.2) -> int:
    c = (cinsiyet or "").strip().lower()
    if c in ["erkek", "male", "m"]:
        bmr = 10 * kilo + 6.25 * boy - 5 * yas + 5
    else:
        bmr = 10 * kilo + 6.25 * boy - 5 * yas - 161
    return int(round(bmr * float(activity_factor)))

def macro_grams_from_percent(target_kcal: float, p_pct: float, f_pct: float, c_pct: float):
    p_g = (p_pct / 100.0) * target_kcal / 4.0
    f_g = (f_pct / 100.0) * target_kcal / 9.0
    c_g = (c_pct / 100.0) * target_kcal / 4.0
    return p_g, f_g, c_g

def build_daily_summary(hedef_kcal: float, p_pct: float, f_pct: float, c_pct: float, totals: dict):
    alinan_kcal = float(totals.get("total_calories", 0))
    alinan_p = float(totals.get("total_protein", 0))
    alinan_f = float(totals.get("total_fat", 0))
    alinan_c = float(totals.get("total_carbs", 0))

    hedef_p_g, hedef_f_g, hedef_c_g = macro_grams_from_percent(hedef_kcal, p_pct, f_pct, c_pct)

    def pct(a, b):
        return 0.0 if b == 0 else round((a / b) * 100.0, 2)

    return {
        "Hedef_Kcal": float(hedef_kcal),
        "Alinan_Kcal": round(alinan_kcal, 2),
        "Kcal_Yuzde": pct(alinan_kcal, float(hedef_kcal)),

        "Hedef_Protein": round(hedef_p_g, 2),
        "Alinan_Protein": round(alinan_p, 2),
        "Protein_Yuzde": pct(alinan_p, hedef_p_g),

        "Hedef_Yag": round(hedef_f_g, 2),
        "Alinan_Yag": round(alinan_f, 2),
        "Yag_Yuzde": pct(alinan_f, hedef_f_g),

        "Hedef_Karb": round(hedef_c_g, 2),
        "Alinan_Karb": round(alinan_c, 2),
        "Karb_Yuzde": pct(alinan_c, hedef_c_g),
    }

@app.get("/health")
def health():
    return jsonify({"status": "ok"})

@app.post("/api/optimize")
def api_optimize():
    print(">>> POST /api/optimize HIT")
    data = request.get_json(force=True) or {}
    print(">>> DATA:", data)

    cinsiyet = data.get("cinsiyet", "male")
    yas = int(data.get("yas", 25))
    kilo = float(data.get("kilo", 70))
    boy = float(data.get("boy", 170))

    activity_factor = float(data.get("activity_factor", 1.2))
    hedef_kalori = calculate_target_calories(cinsiyet, yas, kilo, boy, activity_factor)

    hedef_protein_yuzde = float(data.get("hedef_protein_yuzde", 30))
    hedef_yag_yuzde = float(data.get("hedef_yag_yuzde", 25))
    hedef_karb_yuzde = float(data.get("hedef_karb_yuzde", 45))

    serving_grams = float(data.get("serving_grams", 100.0))

    total_days = int(data.get("hedef_sure", 30))
    total_days = max(1, min(total_days, 60))

    # solver'ı az çalıştır -> hızlı
    DAYS_TO_SOLVE = int(data.get("days_to_solve", 3))
    DAYS_TO_SOLVE = max(1, min(DAYS_TO_SOLVE, total_days))

    MAX_REPEAT = int(data.get("max_repeat", 2))

    prev_day_foods = set()
    used_count = defaultdict(int)

    diyet_seed = {}
    ozet_seed = {}
    last_good_totals = None

    for day in range(1, DAYS_TO_SOLVE + 1):
        forbid_today = set(prev_day_foods)
        for food, cnt in used_count.items():
            if cnt >= MAX_REPEAT:
                forbid_today.add(food)

        base_params = {
            "cinsiyet": cinsiyet,
            "yas": yas,
            "kilo": kilo,
            "boy": boy,
            "activity_factor": activity_factor,
            "serving_grams": serving_grams,
        }

        attempts = [
            {"forbidden_breakfast": list(forbid_today), "forbidden_ld": list(forbid_today)},
            {"forbidden_breakfast": list(prev_day_foods), "forbidden_ld": list(prev_day_foods)},
            {"forbidden_breakfast": [], "forbidden_ld": []},
        ]

        plan = None
        for a in attempts:
            params = dict(base_params)
            params.update(a)
            cand = optimize_diet(params)
            if cand.get("status") == "Optimal":
                plan = cand
                break

        if plan is None:
            return jsonify({
                "success": False,
                "message": f"Gün {day} için uygun diyet bulunamadı (kısıtlar çok sıkı).",
            }), 400

        meals = plan.get("meals", {})
        sabah = meals.get("Sabah", [])
        oglen = meals.get("Oglen", [])
        aksam = meals.get("Aksam", [])

        diyet_seed[f"Gun_{day}"] = {
            "Sabah": {f: round(serving_grams, 2) for f in sabah},
            "Oglen": {f: round(serving_grams, 2) for f in oglen},
            "Aksam": {f: round(serving_grams, 2) for f in aksam},
        }

        ozet_seed[f"Gun_{day}"] = build_daily_summary(
            hedef_kalori,
            hedef_protein_yuzde,
            hedef_yag_yuzde,
            hedef_karb_yuzde,
            plan.get("totals", {})
        )

        last_good_totals = plan.get("totals", {})

        today_foods = set(sabah + oglen + aksam)
        for f in today_foods:
            used_count[f] += 1
        prev_day_foods = today_foods

    random.seed(42)

    seed_days = [diyet_seed[f"Gun_{i}"] for i in range(1, DAYS_TO_SOLVE + 1)]
    seed_summ = [ozet_seed[f"Gun_{i}"] for i in range(1, DAYS_TO_SOLVE + 1)]

    diyet_listesi = {}
    gunluk_ozet = {}

    for day in range(1, total_days + 1):
        if (day - 1) % 7 == 0:
            order = list(range(len(seed_days)))
            random.shuffle(order)

        base = seed_days[order[(day - 1) % len(order)]]
        base_sum = seed_summ[order[(day - 1) % len(order)]]

        meals_order = ["Sabah", "Oglen", "Aksam"]
        rot = (day - 1) % 3
        rotated = meals_order[rot:] + meals_order[:rot]

        gram_factor = random.choice([0.95, 1.00, 1.05, 1.10, 1.15])

        new_day = {}
        for src_meal, dst_meal in zip(meals_order, rotated):
            new_day[dst_meal] = {
                food: round(float(amount) * gram_factor, 2)
                for food, amount in base[src_meal].items()
            }

        diyet_listesi[f"Gun_{day}"] = new_day

        scaled_sum = dict(base_sum)
        scaled_sum["Alinan_Kcal"] = round(float(base_sum.get("Alinan_Kcal", 0)) * gram_factor, 2)
        scaled_sum["Alinan_Protein"] = round(float(base_sum.get("Alinan_Protein", 0)) * gram_factor, 2)
        scaled_sum["Alinan_Yag"] = round(float(base_sum.get("Alinan_Yag", 0)) * gram_factor, 2)
        scaled_sum["Alinan_Karb"] = round(float(base_sum.get("Alinan_Karb", 0)) * gram_factor, 2)

        gunluk_ozet[f"Gun_{day}"] = scaled_sum

    return jsonify({
        "success": True,
        "toplam_maliyet": float((last_good_totals or {}).get("total_cost", 0.0)),
        "gunluk_ozet": gunluk_ozet,
        "diyet_listesi": diyet_listesi
    })

if __name__ == "__main__":
    app.run(debug=True, port=5004)
