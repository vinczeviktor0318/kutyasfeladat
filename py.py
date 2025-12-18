import sqlite3

conn = sqlite3.connect("kutyak.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS kutyak (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    neve TEXT,
    fajta TEXT,
    kor INTEGER,
    gazdaneve TEXT
)
""")

cur.execute("SELECT COUNT(*) FROM kutyak")
if cur.fetchone()[0] == 0:
    cur.executemany(
        "INSERT INTO kutyak (neve, fajta, kor, gazdaneve) VALUES (?, ?, ?, ?)",
        [
            ("Bodri", "Mudi", 4, "Kiss Anna"),
            ("Luna", "Labrador", 2, "Nagy Péter"),
            ("Rex", "Német juhász", 6, "Szabó Gábor"),
            ("Morzsi", "Puli", 7, "Tóth Éva"),
            ("Bella", "Francia bulldog", 3, "Varga Zoltán"),
            ("Max", "Golden retriever", 5, "Kovács Dóra"),
            ("Zsömi", "Tacskó", 1, "Farkas László"),
            ("Pötty", "Beagle", 4, "Molnár Júlia"),
            ("Dió", "Border collie", 2, "Horváth Márk"),
            ("Coco", "Csivava", 8, "Balogh Noémi"),
        ]
    )
    conn.commit()

def menu():
    print("\n[1] Létrehozás")
    print("[2] Listázás")
    print("[0] Kilépés")

while True:
    menu()
    val = input("Választás: ")

    if val == "1":
        neve = input("Kutya neve: ")
        fajta = input("Fajta: ")
        kor = int(input("Kor: "))
        gazda = input("Gazda neve: ")

        cur.execute(
            "INSERT INTO kutyak (neve, fajta, kor, gazdaneve) VALUES (?, ?, ?, ?)",
            (neve, fajta, kor, gazda)
        )
        conn.commit()
        print("✔ Kutya hozzáadva")

    elif val == "2":
        print("\n--- Kutyák ---")
        for k in cur.execute("SELECT neve, fajta, kor, gazdaneve FROM kutyak"):
            print(f"{k[0]} | {k[1]} | {k[2]} év | Gazda: {k[3]}")

    elif val == "0":
        break

    else:
        print("Hibás választás")

conn.close()
