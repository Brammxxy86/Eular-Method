# Simulasi PDB Indonesia: Model Solow + Metode Euler
TA-09 Pemodelan dan Simulasi. Bayu Muhammad Ramadhan (301240008, 5A).

## Menjalankan di localhost (VS Code)
    python -m venv .venv
    .venv\Scripts\activate          (Mac/Linux: source .venv/bin/activate)
    pip install -r requirements.txt
    streamlit run app.py
Buka http://localhost:8501. Untuk notebook: pasang ekstensi Jupyter di VS Code, lalu buka `TA09_Simulasi.ipynb`.

## Berkas
- `app.py` aplikasi web, `model.py` Euler dan model Solow
- `dataset.csv` PDB Indonesia 2000-2025 (World Bank, via github.com/datasets/gdp)
- `Procfile` disiapkan bila ingin deploy ke Railway
