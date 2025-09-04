import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="CSV Analyzer Dashboard", layout="wide")
st.title("📊 CSV Analyzer Dashboard")

uploaded_file = st.file_uploader("Upload a CSV file", type=['csv'])

if uploaded_file is not None:
    with st.spinner("Uploading and analyzing..."):
        files = {'file': uploaded_file.getvalue()}
        response = requests.post("http://localhost:5000/upload", files={'file': uploaded_file})
        if response.status_code == 200:
            result = response.json()
            if result['status'] == 'success':
                summary = result['summary']
                st.success("Analysis Complete ✅")

                st.subheader("🔹 File Summary")
                st.write(f"**Shape:** {summary['shape']}")
                st.write(f"**Columns:** {summary['columns']}")

                st.subheader("🔸 Missing Values")
                st.json(summary['missing_values'])

                st.subheader("📈 Mean of Numeric Columns")
                st.json(summary['mean'])

                st.subheader("📉 Median of Numeric Columns")
                st.json(summary['median'])
            else:
                st.error(result['message'])
        else:
            st.error("Failed to connect to Flask backend.")
