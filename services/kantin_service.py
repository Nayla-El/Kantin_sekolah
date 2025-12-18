import json
from data.repository import load_db, save_db
from datetime import datetime

class KantinService:
    @staticmethod
    def buat_pesanan_baru(user_id, item):
        try:
            db = load_db()
            # Pastikan ID pesanan unik
            order_id = f"ORD-{int(datetime.now().timestamp())}"
            
            # Format data harus persis seperti yang diminta dashboard kasir
            order_baru = {
                "id": order_id,
                "user_id": user_id,
                "items": [{
                    "id": item['id'],
                    "nama": item['nama'],
                    "qty": 1
                }],
                "total": item['harga'], # Menggunakan 'total' agar kasir tidak bingung
                "status": "Menunggu",
                "waktu": datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            
            db['orders'].append(order_baru)
            save_db(db)
            return True
        except Exception as e:
            print(f"Error saat membuat pesanan: {e}")
            return False

    @staticmethod
    def proses_pembayaran_kasir(order_id, metode):
        try:
            db = load_db()
            # Cari pesanan berdasarkan ID
            order = next((o for o in db['orders'] if o['id'] == order_id), None)
            
            if order and order['status'] == "Menunggu":
                user = next((u for u in db['users'] if u['id'] == order['user_id']), None)
                
                if user and user['saldo'] >= order['total']:
                    # 1. Update status
                    order['status'] = "Lunas"
                    # 2. Potong saldo
                    user['saldo'] -= order['total']
                    
                    # 3. Buat notifikasi untuk Lusi
                    notif = {
                        "id": f"NOTIF-{int(datetime.now().timestamp())}",
                        "user_id": user['id'],
                        "pesan": f"Nisa membeli {order['items'][0]['nama']}",
                        "total": order['total'],
                        "waktu": datetime.now().strftime("%H:%M")
                    }
                    db['notifications'].append(notif)
                    
                    save_db(db)
                    return True
            return False
        except Exception as e:
            print(f"Error saat pembayaran: {e}")
            return False

    @staticmethod
    def get_notifikasi_orangtua(siswa_id):
        db = load_db()
        # Menggunakan .get() agar tidak error jika notifications kosong
        return [n for n in db.get('notifications', []) if n['user_id'] == siswa_id]