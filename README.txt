# Retail Sales Analytics

A beginner-friendly Streamlit dashboard for exploring retail sales.

## Files
- `app.py` — dashboard application
- `sales_data.csv` — sample retail sales data (synthetic example data)
- `requirements.txt` — required Python packages

## Run on Windows PowerShell
1. Extract this folder.
2. Open PowerShell in this folder.
3. Activate your virtual environment if you already created one:
   `..\venv\Scripts\Activate.ps1` (if the venv folder is in the parent folder)
   or `\.\venv\Scripts\Activate.ps1` (if venv is inside this folder).
4. Install packages if needed: `python -m pip install -r requirements.txt`
5. Start the dashboard: `python -m streamlit run app.py`
6. Open the local URL shown in PowerShell (usually http://localhost:8501).

The CSV contains generated sample data, not actual business records. You can replace it with your own data while keeping the column names used by the app.
