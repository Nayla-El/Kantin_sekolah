from flask import Flask, render_template, request, redirect, url_for, session, flash
import os

# Import Layer Arsitektur
from data.repository import load_db
from services.kantin_service import KantinService
from middleware import login_required, roles_required

app = Flask(__name__)
app.secret_key = 'kantin_ungu_nisa_sinta_dina_lusi'

# --- 1. HALAMAN UTAMA & LOGIN ---

@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for(f"dashboard_{session['user']['role']}"))
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username_input = request.form.get('username').lower().strip()
    role_input = request.form.get('role')
    
    db = load_db()
    user = next((u for u in db['users'] if u['username'] == username_input and u['role'] == role_input), None)
    
    if user:
        session['user'] = user
        flash(f"Halo {user['username'].capitalize()}, selamat datang!", "success")
        return redirect(url_for(f"dashboard_{user['role']}"))
    
    flash("Username tidak terdaftar atau Peran salah!", "danger")
    return redirect(url_for('index'))

@app.route('/logout')
def logout():
    session.clear()
    flash("Anda telah keluar dari sistem.", "success")
    return redirect(url_for('index'))

# --- 2. DASHBOARD SISWA (NISA) ---

@app.route('/siswa/dashboard')
@login_required
@roles_required('siswa')
def dashboard_siswa():
    db = load_db()
    return render_template('siswa/beranda.html', menu=db['menu'])

@app.route('/siswa/pesan/<item_id>')
@login_required
@roles_required('siswa')
def tambah_pesanan(item_id):
    db = load_db()
    menu_item = next((m for m in db['menu'] if m['id'] == item_id), None)
    user = session['user']

    if menu_item and menu_item['stok'] > 0:
        # Cek apakah harga melebihi saldo atau limit (Logic sederhana)
        if user['saldo'] >= menu_item['harga']:
            if KantinService.buat_pesanan_baru(user['id'], menu_item):
                flash(f"Berhasil memesan {menu_item['nama']}! Silakan ke kasir Sinta.", "success")
            else:
                flash("Gagal membuat pesanan.", "danger")
        else:
            flash("Saldo Anda tidak cukup!", "danger")
    else:
        flash("Stok habis atau menu tidak ditemukan.", "danger")
        
    return redirect(url_for('dashboard_siswa'))

# --- 3. DASHBOARD KASIR (SINTA) ---

@app.route('/kasir/dashboard')
@login_required
@roles_required('kasir')
def dashboard_kasir():
    db = load_db()
    orders_pending = [o for o in db['orders'] if o['status'] == 'Menunggu']
    return render_template('kasir/dashboard.html', orders=orders_pending)

@app.route('/kasir/bayar/<order_id>')
@login_required
@roles_required('kasir')
def bayar_pesanan(order_id):
    if KantinService.proses_pembayaran_kasir(order_id, "Digital"):
        flash("Pembayaran Berhasil! Notifikasi dikirim ke Lusi.", "success")
    else:
        flash("Gagal memproses pembayaran.", "danger")
    return redirect(url_for('dashboard_kasir'))

# --- 4. DASHBOARD ADMIN (DINA) ---

@app.route('/admin/dashboard')
@login_required
@roles_required('admin')
def dashboard_admin():
    db = load_db()
    return render_template('admin/dashboard.html', menu=db['menu'])

# --- 5. DASHBOARD ORANG TUA (LUSI) ---

@app.route('/orangtua/dashboard')
@login_required
@roles_required('orangtua')
def dashboard_orangtua():
    siswa_id = session['user'].get('anak_id')
    notif = KantinService.get_notifikasi_orangtua(siswa_id)
    return render_template('orangtua/notifikasi.html', notifications=notif)

if __name__ == '__main__':
    app.run(debug=True)