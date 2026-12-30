@echo off
title SI-STUNTING: Sistem Deteksi Dini Stunting Balita
echo ========================================================
echo   MENJALANKAN SERVER WEBSITE SI-STUNTING (STREAMLIT)
echo   Metode: Stacking Ensemble (Random Forest + XGBoost) Berbasis SMOTE-NC
echo   Standar: Permenkes RI No. 2/2020 ^& WHO Child Growth Standards
echo ========================================================
echo.
echo Menyiapkan dan menjalankan server aplikasi (tunggu 5-15 detik, browser akan terbuka otomatis)...
cd /d "c:\xampp\src\SKRIPSI"

REM Jalankan aplikasi Streamlit (otomatis membuka browser setelah server siap)
python -m streamlit run "c:\xampp\src\SKRIPSI\app.py" --server.port 8501 --server.headless false --browser.gatherUsageStats false

echo.
echo Jika server terhenti, tekan tombol apapun untuk menutup jendela ini.
pause
