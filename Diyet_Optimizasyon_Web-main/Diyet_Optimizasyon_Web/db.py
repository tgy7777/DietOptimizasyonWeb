import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "diet.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS foods (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        calories REAL NOT NULL,
        protein REAL NOT NULL,
        fat REAL NOT NULL,
        carbs REAL NOT NULL,
        cost_per_100g REAL NOT NULL
    );
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        weight REAL,
        height REAL,
        diagnosis TEXT
    );
    """)


    cur.execute("""
    CREATE TABLE IF NOT EXISTS diets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER NOT NULL,
        total_cost REAL,
        total_calories REAL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (patient_id) REFERENCES patients(id)
    );
    """)

    
    cur.execute("""
    CREATE TABLE IF NOT EXISTS diet_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        diet_id INTEGER NOT NULL,
        food_id INTEGER NOT NULL,
        grams REAL NOT NULL,
        FOREIGN KEY (diet_id) REFERENCES diets(id),
        FOREIGN KEY (food_id) REFERENCES foods(id)
    );
    """)

    conn.commit()
    conn.close()


def import_foods_from_csv():
    """
    data/foods.csv dosyasını okuyup foods tablosuna yükler.
    Bu fonksiyon direkt çağrılmaz, ensure_foods_loaded içinden çağırıyoruz.
    """
    import pandas as pd

    csv_path = Path(__file__).parent / "data" / "foods.csv"
    if not csv_path.exists():
        print("[WARN] data/foods.csv bulunamadı, gıdalar import edilmedi.")
        return

    df = pd.read_csv(csv_path)

    conn = get_connection()
    cur = conn.cursor()

    for _, row in df.iterrows():
        cur.execute("""
            INSERT INTO foods (name, calories, protein, fat, carbs, cost_per_100g)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            row["name"],
            row["calories"],
            row["protein"],
            row["fat"],
            row["carbs"],
            row["cost_per_100g"]
        ))

    conn.commit()
    conn.close()
    print(f"[INFO] {len(df)} adet gıda foods tablosuna yüklendi.")


def ensure_foods_loaded():
    """
    Eğer foods tablosu boşsa, foods.csv'den otomatik doldurur.
    """
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS cnt FROM foods;")
    row = cur.fetchone()
    conn.close()

    count = row["cnt"] if row else 0

    if count == 0:
        print("[INFO] foods tablosu boş, foods.csv import ediliyor...")
        import_foods_from_csv()
    else:
        print(f"[INFO] foods tablosunda zaten {count} kayıt var, import gerekmedi.")

