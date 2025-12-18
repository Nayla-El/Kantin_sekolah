import json
import os

# Fungsi untuk mengambil path database.json secara dinamis
def get_db_path():
    # Mengarah ke file database.json di root folder
    return os.path.join(os.path.dirname(__file__), '..', 'database.json')

def load_db():
    """Membaca data dari file JSON"""
    try:
        with open(get_db_path(), 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"users": [], "menu": [], "orders": [], "notifications": []}

def save_db(data):
    """Menyimpan data kembali ke file JSON"""
    with open(get_db_path(), 'w') as f:
        json.dump(data, f, indent=4)

def get_total_belanja_hari_ini(id_siswa):
    """Menghitung total belanja siswa hari ini dari data JSON"""
    from datetime import datetime
    db = load_db()
    today = datetime.now().strftime("%Y-%m-%d")
    
    # Filter order yang milik siswa, status Selesai, dan terjadi hari ini
    total = sum(
        order['total_harga'] for order in db.get('orders', [])
        if order['siswa_id'] == id_siswa 
        and order['status'] == 'Selesai' 
        and order.get('tanggal') == today
    )
    return total