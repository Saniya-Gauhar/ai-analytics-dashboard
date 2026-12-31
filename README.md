# AI Analytics Dashboard

Upload a CSV or Excel file, explore it with charts, and ask questions in plain English.
**Live demo:** https://ai-analytics-dashboard-ypjz9qmcgekpbtwapxaxfa.streamlit.app
## Screenshot
<img width="1910" height="835" alt="Screenshot 2026-12-31 164019" src="https://github.com/user-attachments/assets/5d2aed57-c2cb-4fe0-b75d-8797af3b56b5" />
<img width="1915" height="823" alt="Screenshot 2026-12-31 164110" src="https://github.com/user-attachments/assets/0af35f7a-eddc-46e1-a15c-dac608196a14" />
<img width="1876" height="488" alt="Screenshot 2026-12-31 164120" src="https://github.com/user-attachments/assets/ffbb79d9-b936-44ad-aab4-626e598edcc3" />

## Features
- Data preview, row, column and missing value counts
- Bar, line and scatter charts
- AI insights using the Gemini API

## Tech
Python, Streamlit, pandas, Plotly, Gemini API

## Run it
1. `pip install -r requirements.txt`
2. Create `.streamlit/secrets.toml` with `GEMINI_API_KEY = "your-key"`
3. `streamlit run app.py`

A summary of the data and the first 5 rows are sent to Gemini, so don't upload private data.
