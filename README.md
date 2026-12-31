# AI Analytics Dashboard

Upload a CSV or Excel file, explore it with charts, and ask questions in plain English.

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
