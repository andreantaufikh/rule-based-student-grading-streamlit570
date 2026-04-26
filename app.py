import streamlit as st
import sqlite3
import pandas as pd
import hashlib

# Connect to database
conn = sqlite3.connect('data.db', check_same_thread=False)
c = conn.cursor()

# Functions for Database Operations
def create_usertable():
    c.execute('CREATE TABLE IF NOT EXISTS userstable(username TEXT,password TEXT)')

def add_userdata(username,password):
    c.execute('INSERT INTO userstable(username,password) VALUES (?,?)',(username,password))
    conn.commit()

def login_user(username,password):
    c.execute('SELECT * FROM userstable WHERE username =? AND password = ?',(username,password))
    data = c.fetchall()
    return data

def make_hashes(password):
    return hashlib.sha256(str.encode(password)).hexdigest()

def check_hashes(password,hashed_text):
    if make_hashes(password) == hashed_text:
        return hashed_text
    return False

# CRUD Functions for Students Data
def create_student_table():
    c.execute('CREATE TABLE IF NOT EXISTS studentstable(id INTEGER PRIMARY KEY AUTOINCREMENT, nim TEXT, nama TEXT, nilai REAL, grade TEXT, keterangan TEXT)')
    conn.commit()

def add_student_data(nim, nama, nilai, grade, keterangan):
    c.execute('INSERT INTO studentstable(nim, nama, nilai, grade, keterangan) VALUES (?,?,?,?,?)',(nim, nama, nilai, grade, keterangan))
    conn.commit()

def view_all_students():
    c.execute('SELECT id, nim, nama, nilai, grade, keterangan FROM studentstable')
    data = c.fetchall()
    return data

def get_student_by_id(id):
    c.execute('SELECT * FROM studentstable WHERE id=?', (id,))
    data = c.fetchall()
    return data

def update_student_data(id, nim, nama, nilai, grade, keterangan):
    c.execute('UPDATE studentstable SET nim=?, nama=?, nilai=?, grade=?, keterangan=? WHERE id=?',(nim, nama, nilai, grade, keterangan, id))
    conn.commit()

def delete_student_data(id):
    c.execute('DELETE FROM studentstable WHERE id=?',(id,))
    conn.commit()


# Rule-Based System Logic
def get_grade_info(nilai):
    """
    Menerapkan konsep Rule-Based System dengan logika IF-THEN.
    """
    if nilai >= 85:
        return 'A', 'Lulus dengan Sangat Baik'
    elif nilai >= 70:
        return 'B', 'Lulus dengan Baik'
    elif nilai >= 55:
        return 'C', 'Lulus dengan Cukup'
    elif nilai >= 40:
        return 'D', 'Tidak Lulus (Kurang)'
    else:
        return 'E', 'Tidak Lulus (Gagal)'

def main():
    st.set_page_config(page_title="Sistem Penilaian Mahasiswa", layout="wide")
    
    # Custom CSS for elegant styling
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background-color: #F8FAFC;
    }
    
    h1, h2, h3 {
        color: #0F172A;
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #3B82F6 0%, #2563EB 100%);
        color: white;
        border-radius: 8px;
        border: none;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 6px -1px rgba(59, 130, 246, 0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 8px -1px rgba(59, 130, 246, 0.4);
        color: white;
    }
    
    /* Inputs */
    .stTextInput>div>div>input, .stNumberInput>div>div>input {
        border-radius: 8px;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #E2E8F0;
    }
    
    /* Dataframes styling */
    [data-testid="stDataFrame"] {
        border-radius: 10px;
        overflow: hidden;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
        border: 1px solid #E2E8F0;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("<h1 style='text-align: center; color: #1E293B;'>🎓 Aplikasi Penilaian Mahasiswa</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #64748B; font-size: 18px; margin-bottom: 2rem;'>Sistem Cerdas Berbasis Rule-Based (IF-THEN) untuk Otomatisasi Penilaian</p>", unsafe_allow_html=True)

    menu = ["Home", "Login", "Register"]
    choice = st.sidebar.selectbox("Menu", menu)

    create_usertable()
    create_student_table()

    if choice == "Home":
        st.subheader("Selamat Datang di Sistem Penilaian Mahasiswa")
        st.write("Silakan Login dari menu samping untuk mengelola data nilai mahasiswa.")
        st.info("Aplikasi ini menggunakan sistem Rule-Based (Logika IF-THEN) untuk menentukan nilai huruf dan keterangan lulus/tidak lulus secara otomatis.")
        
        st.markdown("### Konsep Rule-Based System yang Digunakan:")
        st.markdown("""
        * **IF** nilai >= 85 **THEN** Grade A (Lulus dengan Sangat Baik)
        * **IF** nilai >= 70 **AND** nilai < 85 **THEN** Grade B (Lulus dengan Baik)
        * **IF** nilai >= 55 **AND** nilai < 70 **THEN** Grade C (Lulus dengan Cukup)
        * **IF** nilai >= 40 **AND** nilai < 55 **THEN** Grade D (Tidak Lulus - Kurang)
        * **IF** nilai < 40 **THEN** Grade E (Tidak Lulus - Gagal)
        """)

    elif choice == "Register":
        st.subheader("Buat Akun Baru")
        new_user = st.text_input("Username")
        new_password = st.text_input("Password",type='password')

        if st.button("Signup"):
            # Check if user exists
            c.execute('SELECT * FROM userstable WHERE username = ?', (new_user,))
            if c.fetchall():
                 st.error("Username sudah ada, silakan pilih username lain!")
            else:
                 add_userdata(new_user,make_hashes(new_password))
                 st.success("Akun berhasil dibuat. Silakan beralih ke menu Login.")

    elif choice == "Login":
        st.subheader("Form Login")
        
        username = st.sidebar.text_input("Username")
        password = st.sidebar.text_input("Password",type='password')
        
        if st.sidebar.button("Login"):
            st.session_state["loggedIn"] = True
            st.session_state["username"] = username
            st.session_state["password"] = password

        if st.session_state.get("loggedIn"):
            hashed_pswd = make_hashes(st.session_state["password"])
            result = login_user(st.session_state["username"], check_hashes(st.session_state["password"], hashed_pswd))
            
            if result:
                st.sidebar.success(f"Berhasil Login sebagai {st.session_state['username']}")
                
                if st.sidebar.button("Logout"):
                    st.session_state["loggedIn"] = False
                    st.rerun()

                # CRUD Interface
                task = st.selectbox("Pilih Menu Manajemen Data", ["Tambah Data", "Lihat Data", "Update Data", "Hapus Data"])
                
                if task == "Tambah Data":
                    st.subheader("Tambah Data Mahasiswa Baru")
                    col1, col2 = st.columns(2)
                    with col1:
                        nim = st.text_input("NIM")
                        nama = st.text_input("Nama Mahasiswa")
                    with col2:
                        nilai = st.number_input("Nilai Angka (0-100)", min_value=0.0, max_value=100.0, step=0.1)
                    
                    if st.button("Simpan Data"):
                        if nim and nama:
                            # Otomatisasi keterangan nilai (Rule-Based System)
                            grade, keterangan = get_grade_info(nilai)
                            add_student_data(nim, nama, nilai, grade, keterangan)
                            st.success(f"Data Mahasiswa {nama} berhasil ditambahkan!")
                            st.info(f"Otomatisasi: Nilai {nilai} => Grade {grade} ({keterangan})")
                        else:
                            st.warning("Pastikan NIM dan Nama sudah terisi!")

                elif task == "Lihat Data":
                    st.subheader("Daftar Nilai Mahasiswa")
                    data = view_all_students()
                    if data:
                        df = pd.DataFrame(data, columns=['ID', 'NIM', 'Nama', 'Nilai Angka', 'Grade', 'Keterangan'])
                        st.dataframe(df, use_container_width=True)
                    else:
                        st.warning("Belum ada data mahasiswa.")

                elif task == "Update Data":
                    st.subheader("Edit Data Mahasiswa")
                    data = view_all_students()
                    if data:
                        df = pd.DataFrame(data, columns=['ID', 'NIM', 'Nama', 'Nilai Angka', 'Grade', 'Keterangan'])
                        st.dataframe(df, use_container_width=True)
                        
                        id_to_update = st.number_input("Masukkan ID Mahasiswa yang akan diupdate", min_value=1, step=1)
                        student_data = get_student_by_id(id_to_update)
                        
                        if student_data:
                            st.write("Data saat ini:")
                            s_id, s_nim, s_nama, s_nilai, s_grade, s_ket = student_data[0]
                            col1, col2 = st.columns(2)
                            with col1:
                                new_nim = st.text_input("NIM Baru", value=s_nim)
                                new_nama = st.text_input("Nama Mahasiswa Baru", value=s_nama)
                            with col2:
                                new_nilai = st.number_input("Nilai Angka Baru (0-100)", min_value=0.0, max_value=100.0, value=float(s_nilai), step=0.1)
                            
                            if st.button("Update Data"):
                                # Otomatisasi keterangan nilai (Rule-Based System)
                                new_grade, new_ket = get_grade_info(new_nilai)
                                update_student_data(id_to_update, new_nim, new_nama, new_nilai, new_grade, new_ket)
                                st.success("Data berhasil diupdate!")
                                st.info(f"Otomatisasi: Nilai {new_nilai} => Grade {new_grade} ({new_ket})")
                        else:
                            st.warning(f"Data dengan ID {id_to_update} tidak ditemukan.")
                    else:
                        st.warning("Belum ada data mahasiswa.")

                elif task == "Hapus Data":
                    st.subheader("Hapus Data Mahasiswa")
                    data = view_all_students()
                    if data:
                        df = pd.DataFrame(data, columns=['ID', 'NIM', 'Nama', 'Nilai Angka', 'Grade', 'Keterangan'])
                        st.dataframe(df, use_container_width=True)
                        
                        id_to_delete = st.number_input("Masukkan ID Mahasiswa yang akan dihapus", min_value=1, step=1)
                        if st.button("Hapus Data"):
                            delete_student_data(id_to_delete)
                            st.success(f"Data dengan ID {id_to_delete} berhasil dihapus!")
                            st.rerun()
                    else:
                        st.warning("Belum ada data mahasiswa.")
                        
            else:
                st.sidebar.error("Username atau Password Salah")

if __name__ == '__main__':
    main()
