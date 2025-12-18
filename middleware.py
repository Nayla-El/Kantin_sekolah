from functools import wraps
from flask import session, redirect, url_for, flash

def login_required(f):
    """Middleware untuk memastikan pengguna sudah login."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            flash("Silakan login terlebih dahulu.", "warning")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def roles_required(*roles):
    """
    Middleware untuk membatasi akses berdasarkan peran (Role-Based Access Control).
    Mendukung peran: 'siswa', 'kasir', 'admin', 'orangtua'[cite: 142, 161].
    """
    def wrapper(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            user = session.get('user')
            if not user or user.get('role') not in roles:
                flash("Anda tidak memiliki izin untuk mengakses halaman ini.", "danger")
                # Arahkan kembali ke dashboard masing-masing jika salah akses
                return redirect(url_for(f"dashboard_{user.get('role')}"))
            return f(*args, **kwargs)
        return decorated_function
    return wrapper