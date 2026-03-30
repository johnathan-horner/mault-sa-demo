import time

import requests
import streamlit as st

API_URL = "http://localhost:8000/metrics"

st.set_page_config(page_title="System Health Dashboard", layout="wide")
st.title("System Health Dashboard")

if "latency_history" not in st.session_state:
    st.session_state.latency_history = []

try:
    data = requests.get(API_URL, timeout=5).json()
except requests.exceptions.RequestException:
    st.error("Cannot reach the API. Is the FastAPI server running?")
    st.stop()

st.session_state.latency_history.append(data["average_latency_ms"])

col1, col2, col3 = st.columns(3)
col1.metric("Total Requests", data["total_requests"])
col2.metric("Avg Latency (ms)", f"{data['average_latency_ms']:.2f}")
col3.metric("Uptime (s)", f"{data['uptime_seconds']:.1f}")

st.subheader("Latency Over Time")
st.line_chart(st.session_state.latency_history)

time.sleep(5)
st.rerun()
