import json

def initialize_database():
    data = {
        "users": [
            {"id": "U01", "username": "nisa", "password": "123", "role": "siswa", "saldo": 100000, "limit_harian": 20000},
            {"id": "U02", "username": "sinta", "password": "123", "role": "kasir"},
            {"id": "U03", "username": "dina", "password": "123", "role": "admin"},
            {"id": "U04", "username": "lusi", "password": "123", "role": "orangtua", "anak_id": "U01"}
        ],
        "menu": [
            {"id": "M01", "nama": "Nasi Goreng Spesial", "harga": 15000, "stok": 20},
            {"id": "M02", "nama": "Mie Ayam Bakso", "harga": 12000, "stok": 15},
            {"id": "M03", "nama": "Es Teh Manis", "harga": 5000, "stok": 50},
            {"id": "M04", "nama": "Es Jeruk", "harga": 8000, "stok": 15},
            {"id": "M05", "nama": "Roti Bakar", "harga": 5000, "stok": 20},
            {"id": "M06", "nama": "Mie Goreng", "harga": 10000, "stok": 15}
        ],
        "orders": [],
        "notifications": []
    }

    with open('database.json', 'w') as f:
        json.dump(data, f, indent=4)
    
    print("--- BERHASIL! Menu baru (Es Jeruk, Roti Bakar, Mie Goreng) sudah masuk ke database ---")

if __name__ == "__main__":
    initialize_database()