import os

import pandas as pd
import plotly.express as px
import streamlit as st
from google import genai

MODEL = "gemini-4-hydrogen"  # change this if Google retires the model

st.set_page_config(page_title="AI Analytics Dashboard", layout="wide")
st.title("AI Analytics Dashboard")
st.write("Upload a CSV or Excel file to see charts and AI insights.")


def load_data(file):
    """Read the uploaded file into a table (DataFrame)."""
    if file.name.lower().endswith(".csv"):
        return pd.read_csv(file)
    return pd.read_excel(file)


def get_api_key():
    """Look for the key in Streamlit secrets, then in environment variables."""
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return os.getenv("GEMINI_API_KEY")
def group_totals(df):
    """Add up the number columns for each group, like each region."""
    numbers = df.select_dtypes("number").columns.tolist()
    text = ""
    for col in df.columns:
        if numbers and col not in numbers and df[col].nunique() <= 20:
            text += df.groupby(col)[numbers].sum().to_string() + "\n\n"
    return text

def ask_ai(df, question):
    """Send a summary of the data (not the whole file) to Gemini."""
    prompt = f"""You are a data analyst. Answer in simple English.
Use only the information below. If it is not enough, say so.
Give only the final answer, without notes on how you worked it out.

Rows: {len(df)}
Column types:
{df.dtypes.to_string()}
Summary statistics:
{df.describe(include="all").to_string()}
Totals by group:
{group_totals(df)}
First 5 rows:
{df.head().to_string()}

Question: {question}"""
    client = genai.Client(api_key=get_api_key())
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text


file = st.file_uploader("Your data file", type=["csv", "xlsx"])
if file is None:
    st.info("Upload a file to begin. You can try sample_sales.csv.")
    st.stop()

try:
    df = load_data(file)
except Exception as error:
    st.error(f"Could not read this file: {error}")
    st.stop()

if df.empty:
    st.warning("This file has no rows.")
    st.stop()

# Quick numbers
col1, col2, col3 = st.columns(3)
col1.metric("Rows", len(df))
col2.metric("Columns", len(df.columns))
col3.metric("Missing values", int(df.isna().sum().sum()))

st.subheader("Data preview")
st.dataframe(df.head(20))

# Charts
st.subheader("Charts")
numbers = df.select_dtypes("number").columns.tolist()
if numbers:
    x = st.selectbox("X axis (group by)", df.columns)
    y = st.selectbox("Y axis (number)", numbers)
    kind = st.radio("Chart type", ["Bar", "Line", "Scatter"], horizontal=True)
    if kind == "Scatter" or x == y:
        chart = px.scatter(df, x=x, y=y)
    else:
        totals = df.groupby(x, as_index=False)[y].sum()
        draw = px.bar if kind == "Bar" else px.line
        chart = draw(totals, x=x, y=y)
    st.plotly_chart(chart)
    if kind != "Scatter":
        st.caption("Bar and line charts show the total for each group.")
else:
    st.info("This file has no number columns to chart.")

# AI part
st.subheader("Ask AI about your data")
question = st.text_input("Question", "What are the 3 most useful insights?")
if st.button("Get insights"):
    if not get_api_key():
        st.error("Gemini API key is missing. Add it to .streamlit/secrets.toml")
    else:
        try:
            with st.spinner("Thinking..."):
                st.write(ask_ai(df, question))
        except Exception as error:
            st.error(f"AI request failed: {error}")
