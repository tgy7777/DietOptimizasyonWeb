from typing import Dict, Any, Tuple
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

breakfast_foods = ["black_olive", "green_olive", "cheddar", "low_fat_white_cheese", "full_fat_white_cheese", "tomato", "cucumber", "egg", "oatmeal", "low_fat_milk", "whole_milk", "tea", "honey", "sausage", "almond", "whole_wheat_bread", "strawberry_jam", "white_bread", "pepper"]
kcal_b = np.array([113,143,353,202,309,19,16,140,351,47,58,269,325,454,42,258,285,276,22], dtype=float)
prot_b = np.array([1.44,1.94,26.99,15.57,16.01,0.89,0.37,13.13,11.35,2.93,2.82,21.56,0.13,23.75,3.83,10.79,0.06,9.41,0.82], dtype=float)
fat_b = np.array([10.78,13.55,26.06,10.12,23.55,0.20,0.32,9.69,5.80,1.52,2.77,0.44,0,38.52,0.72,3.35,0.06,3.22,0.16], dtype=float)
fiber_b = np.array([3.26,3.15,0,0,0,1.10,0.52,0,12.24,0,0,46.68,0,1.81,4.98,4.86,1.35,4.32,1.98], dtype=float)
sugar_b = np.array([0,0,0,0.64,0,1.18,0.73,0,0.09,0,0,1.49,31.81,0,0.99,0,21.55,0,0.99], dtype=float)
carb_b = np.array([1.01,1.73,2.56,12.18,8.21,2.86,2.75,0,57.27,5.43,5.57,21.37,81.23,2.17,2.47,43.66,70.27,50.13,3.43], dtype=float)
nb = len(breakfast_foods)

main_foods = ["anchovy","seabass","salmon","tuna","baked_potato","meatball","steak","minced_meat_cauliflower","peas","grilled_chicken","beef_liver","spinach","mixed_pizza","tarhana_soup","mushroom_soup","lentil_soup","broccoli","vegetable_soup","lahmacun","raw_kofte","iskender_with_butter","stuffed_pepper_olive_oil","manti","chicken_saute","french_fries","adana_wrap","okra","white_cabbage","broccoli_steamed","california_roll","liver_skewer","peas_with_meat","baked_turkey","hummus","grilled_ribeye","kapuska","kaygana","minced_meat_eggplant","eggplant_kebab","tas_kebab","chicken_with_peas","green_beans","barbunya_olive_oil","stuffed_pepper","chicken_meatball","chicken_wings","chicken_durum","tantuni","meatball_stew"]
kcal_m = np.array([197,95.6,130.7,204,203,199.8,250,25,84,165,175,76,114,93,366,186,53.5,62.6,62.9,35,53.8,403.9,50.2,773.4,343.2,92.3,47,94.9,243.8,446,325,20,20,9,0,191,79,141,242,182,59,178,67,102,61,71,44,70,176,152,191,124,168,71], dtype=float)[:len(main_foods)]
prot_m = np.array([16.95,21.4,18.4,26.9,7.8,15.9,26,1.9,5.4,31,27,2.5,2.8,2,9.9,5.8,0.9,1.8,2.4,2.4,1.8,19.7,2.2,36,11.7,1.8,23.5,12.1,3.3,15.4,27.81,2.1,1.3,3.2,5,20.5,6.1,20.1,5.9,18.9,2.5,7.8,4,9.1,5,7.6,2.2,3,2.3,13.8,17.5,17.2,19.3,3.6], dtype=float)[:len(main_foods)]
fat_m = np.array([14.36,10,6.3,9.6,14.4,12.5,15,0.3,0.2,3.6,4.7,4.6,3.4,0.2,4.8,4.3,3.2,3.9,3,0.4,3,19.1,0.3,44,19.1,4.9,20,4,14.8,26,45.5,0.2,0.2,0.2,4,9.1,2.7,6.6,17.8,11,3.2,9.3,4.3,4.5,1.3,2.4,0.4,2.3,12.5,7.5,12.8,14.6,22.3,2.4], dtype=float)[:len(main_foods)]
fiber_m = np.array([0,0,0,0,1.5,0.8,0,2,5.5,0,0,2.4,3,0.4,0,2.3,0.9,0.6,2.8,3.3,1.6,3.5,6.5,0.8,1.8,2.5,1.2,1.2,3.8,1.5,6,5.1,2.9,2.4,2,0,2.2,0,5,0,2.5,1.1,1.8,1.9,1.2,1.5,2.1,3.6,1.4,1,0,2.5,3.1,0.8], dtype=float)[:len(main_foods)]
sugar_m = np.array([0.5,0,0,0,2,3,0,4,5.9,0,0,1,1,1,3,6,1.8,0.4,2,1.4,2.2,2.8,1.5,2,0.5,3.5,2,1.5,0.3,1.2,3,1.5,3,1.5,0.5,0,5,0,0.5,0,3,1,2,1,1,3,2.5,4,6,0,0,2,1,2], dtype=float)[:len(main_foods)]
carb_m = np.array([2.25,0,0,0,10.27,12,0,4.97,15.6,0,5.2,5.71,18.19,20.48,71.7,30.51,12,5,15,7,8,46.5,32,14.5,31,18,22.5,3.5,41,27.5,15.02,2.2,3.02,1.87,19,6.71,7.15,0,13.48,0.58,4.89,15.5,2.77,4.78,7.05,4.2,6.99,9.55,13.65,7.54,0,6.05,8.42,8.55], dtype=float)[:len(main_foods)]

extra_foods = ["salad","ayran","cola","salgam","orange_juice","apple","pear","grape","blueberry","mandarin","orange","watermelon","cacik","bulgur_pilavi","rice","pasta"]
kcal_e = np.array([18,38,42,10,45,52,57,69,57,53,47,30,65,114,93,366], dtype=float)
prot_e = np.array([1.2,2,0,0.5,0.7,0.3,0.4,0.7,0.7,0.8,0.8,0.6,3.5,2.8,2,9.9], dtype=float)
fat_e  = np.array([0.2,2.1,0,0.1,0.2,0.2,0.1,0.2,0.3,0.3,0.1,0.2,3,3.4,0.2,4.8], dtype=float)
fiber_e = np.array([1.8,0,0,0,0.2,2.4,3.1,0.9,2.4,3.1,0.9,2.4,1.8,3,0.4,0], dtype=float)
sugar_e = np.array([1.5,2.8,10.6,0,8.4,10.4,9.8,15.5,10,10.6,9.4,6.2,3,1,1,3], dtype=float)
carb_e = np.array([3.5,2.8,10.6,2.2,10.4,13.8,15.2,18.1,14.5,13.3,11.8,7.6,4.5,18.19,20.48,71.7], dtype=float)

n_main = len(main_foods)
ld_foods = main_foods + extra_foods
kcal_ld = np.concatenate([kcal_m, kcal_e])
prot_ld = np.concatenate([prot_m, prot_e])
fat_ld = np.concatenate([fat_m, fat_e])
fiber_ld = np.concatenate([fiber_m, fiber_e])
sugar_ld = np.concatenate([sugar_m, sugar_e])
carb_ld = np.concatenate([carb_m, carb_e])
n_ld = len(ld_foods)

def calc_tdee(params: Dict[str, Any]) -> Tuple[float, float]:
    c = (params.get("cinsiyet") or "m").lower()
    a = int(params.get("yas") or 25)
    w = float(params.get("kilo") or 70)
    h = float(params.get("boy") or 170)
    bmr = 10*w + 6.25*h - 5*a + (5 if c[0] == 'e' else -161)
    return bmr * float(params.get("activity_factor", 1.2)), w

def build_constraints(E: float, W: float, fb=None, fl=None, relax=False):
    fb, fl = fb or [], fl or []

    # Energy bounds (kcal)
    c_min, c_max = (0.7*E, 1.3*E) if relax else (0.9*E, 1.1*E)

    # Protein bounds (g/day) – relax daha geniş olmalı
    # Strict hedefin 1.2–1.5 g/kg ise minimumu 1.2W yapıyoruz.
    p_min = 1.0*W if relax else 1.2*W

    n_tot = nb + 2*n_ld
    idx_xB, idx_xL, idx_xD = 0, nb, nb + n_ld

    A, LB, UB = [], [], []
    def add_row(bv, lv, l, u):
        r = np.zeros(n_tot)
        r[idx_xB:idx_xB+nb] = bv
        r[idx_xL:idx_xL+n_ld] = lv
        r[idx_xD:idx_xD+n_ld] = lv
        A.append(r); LB.append(l); UB.append(u)

    # Calories + Protein
    add_row(kcal_b, kcal_ld, c_min, c_max)
    add_row(prot_b, prot_ld, p_min, 1000)

    # Macro & fiber constraints
    if relax:
        # Daha geniş aralıklar (isteğe göre ayarlanabilir)
        add_row(fat_b,  fat_ld,  0.15*E/9, 0.40*E/9)
        add_row(carb_b, carb_ld, 0.35*E/4, 0.55*E/4)  # <-- CARB (RELAX)
        add_row(fiber_b, fiber_ld, 10, 45)
        # İstersen sugar da relax'ta eklenebilir (yorum satırı)
        # add_row(sugar_b, sugar_ld, -np.inf, 0.12*E/4)
    else:
        add_row(fat_b,  fat_ld,  0.20*E/9, 0.35*E/9)
        add_row(carb_b, carb_ld, 0.40*E/4, 0.50*E/4)  # <-- CARB (STRICT)
        add_row(fiber_b, fiber_ld, 10, 35)
        # İstersen sugar da strict'te eklenebilir:
        # add_row(sugar_b, sugar_ld, -np.inf, 0.10*E/4)

    # Her ana öğünde en az 1 ana yemek (main_foods içinden)
    for idx in [idx_xL, idx_xD]:
        r = np.zeros(n_tot)
        r[idx:idx+n_main] = 1
        A.append(r); LB.append(1); UB.append(2)

    # Forbidden breakfast items
    for j in fb:
        r = np.zeros(n_tot); r[j] = 1
        A.append(r); LB.append(-np.inf); UB.append(0)

    # Forbidden lunch/dinner items
    for i in fl:
        r1 = np.zeros(n_tot); r2 = np.zeros(n_tot)
        r1[idx_xL+i] = 1
        r2[idx_xD+i] = 1
        A.extend([r1, r2]); LB.extend([-np.inf, -np.inf]); UB.extend([0, 0])

    return LinearConstraint(np.vstack(A), np.array(LB), np.array(UB)), Bounds(0, 1), np.ones(n_tot, int), n_tot

def build_objective(n_tot: int):
    c = np.zeros(n_tot)
    c[0:nb] = 0.5*prot_b + 0.2*fiber_b - 0.5*sugar_b
    c[nb:nb+n_ld] = 0.5*prot_ld + 0.2*fiber_ld - 0.5*sugar_ld
    c[nb+n_ld:] = c[nb:nb+n_ld]
    return -c

def optimize_diet(params: Dict[str, Any]) -> Dict[str, Any]:
    try:
        E, W = calc_tdee(params)
        fb = [breakfast_foods.index(f) for f in params.get("forbidden_breakfast", []) if f in breakfast_foods]
        fl = [ld_foods.index(f) for f in params.get("forbidden_ld", []) if f in ld_foods]

        # Önce sıkı kısıtlarla dene, olmazsa relax modunda dene
        res = None
        for relax_mode in [False, True]:
            constr, bounds, integ, n_tot = build_constraints(E, W, fb, fl, relax=relax_mode)
            res = milp(
                c=build_objective(n_tot),
                constraints=[constr],
                bounds=bounds,
                integrality=integ,
                options={"time_limit": 5.0}
            )
            if res.success:
                break

        if res is None or not res.success:
            return {"status": "Infeasible"}

        x = res.x
        B = [breakfast_foods[i] for i in range(nb) if x[i] > 0.5]
        L = [ld_foods[i] for i in range(n_ld) if x[nb + i] > 0.5]
        D = [ld_foods[i] for i in range(n_ld) if x[nb + n_ld + i] > 0.5]

        s = float(params.get("serving_grams") or 100.0) / 100.0
        iB = [breakfast_foods.index(f) for f in B]
        iL = [ld_foods.index(f) for f in L]
        iD = [ld_foods.index(f) for f in D]

        cal = (kcal_b[iB].sum() + kcal_ld[iL].sum() + kcal_ld[iD].sum()) * s
        pro = (prot_b[iB].sum() + prot_ld[iL].sum() + prot_ld[iD].sum()) * s
        fat = (fat_b[iB].sum() + fat_ld[iL].sum() + fat_ld[iD].sum()) * s
        carb = (carb_b[iB].sum() + carb_ld[iL].sum() + carb_ld[iD].sum()) * s

        m = {"Sabah": B, "Oglen": L, "Aksam": D}
        return {
            "status": "Optimal",
            "items": [{"meal": k, "food_name": f, "grams": s*100} for k, v in m.items() for f in v],
            "totals": {
                "total_calories": round(cal, 1),
                "total_protein": round(pro, 1),
                "total_fat": round(fat, 1),
                "total_carbs": round(carb, 1),
                "tdee_target": round(E, 1)
            },
            "meals": m
        }
    except Exception as e:
        return {"status": "Error", "error": str(e)}
