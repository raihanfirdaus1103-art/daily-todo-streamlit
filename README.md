# Daily To-Do List

Aplikasi daftar tugas harian menggunakan Python, Streamlit, dan `st.session_state`.

## Fitur
- Tambah, edit, dan hapus tugas (CRUD)
- Status selesai/belum selesai
- Tanggal pengerjaan dan prioritas
- Filter dan pengurutan tugas
- Statistik dan progress penyelesaian
- Konfirmasi sebelum menghapus tugas atau reset semua data
- Penyimpanan sementara di Session State, tanpa database

## Cara menjalankan

1. Pastikan Python 3.9 atau lebih baru sudah terpasang.
2. Buka terminal pada folder proyek.
3. (Opsional tetapi disarankan) Buat virtual environment:

   Windows:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   macOS/Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Instal dependensi:

   ```bash
   pip install -r requirements.txt
   ```

5. Jalankan aplikasi:

   ```bash
   streamlit run app.py
   ```

6. Aplikasi akan terbuka di browser, biasanya pada `http://localhost:8501`.

## Catatan Session State
Data tugas disimpan dalam `st.session_state["tasks"]`. Data bersifat sementara dan tidak menggunakan database atau penyimpanan permanen. Data dapat hilang ketika sesi berakhir, server dimulai ulang, atau aplikasi di-reset.
