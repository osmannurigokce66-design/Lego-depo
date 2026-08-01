import json
import os

depo_file = "depo.json"

eski_depo = []
if os.path.exists(depo_file):
    try:
        with open(depo_file, "r", encoding="utf-8") as f:
            mevcut_data = json.load(f)
            eski_depo = mevcut_data.get("tum_depo", [])
    except Exception as e:
        print(f"Eski depo okunurken hata oluştu: {e}")

yeni_taranan_legos = [
    { "id": 101, "name": "Peugeot 9X8 24h Le Mans Hybrid", "setNum": "42156", "category": "Technic", "price": 4200, "pieces": 1775, "age": "18+", "img": "https://cdn.rebrickable.com/media/sets/42156-1.jpg", "desc": "Hibrit hiper araba maketi." },
    { "id": 102, "name": "Yamaha MT-10 SP", "setNum": "42159", "category": "Technic", "price": 5800, "pieces": 1478, "age": "18+", "img": "https://cdn.rebrickable.com/media/sets/42159-1.jpg", "desc": "Motosiklet maketi." },
    { "id": 103, "name": "Lotus Evija", "setNum": "76907", "category": "Speed Champions", "price": 850, "pieces": 247, "age": "8+", "img": "https://cdn.rebrickable.com/media/sets/76907-1.jpg", "desc": "Elektrikli hiper otomobil." },
    { "id": 104, "name": "Concorde Uçağı", "setNum": "10318", "category": "Icons", "price": 7200, "pieces": 2083, "age": "18+", "img": "https://cdn.rebrickable.com/media/sets/10318-1.jpg", "desc": "Süpersonik yolcu uçağı." }
]

yeni_vitrin = yeni_taranan_legos

mevcut_id_ler = {item['id'] for item in yeni_taranan_legos}
birlesik_depo = yeni_taranan_legos + [item for item in eski_depo if item['id'] not in mevcut_id_ler]

depo_data = {
    "vitrin": yeni_vitrin,
    "tum_depo": birlesik_depo
}

with open(depo_file, "w", encoding="utf-8") as f:
    json.dump(depo_data, f, ensure_ascii=False, indent=2)

print("Depo basariyla guncellendi!")
