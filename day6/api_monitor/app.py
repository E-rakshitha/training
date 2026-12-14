"""Streamlit dashboard.  Run with:  streamlit run app.py"""
import json
import pandas as pd
import streamlit as st

from monitor import ConfigError, load_config, run_checks, validate_config, DEFAULT_SETTINGS
from reporter import print_console_report, save_csv, setup_logging, summarize

setup_logging()
st.set_page_config(page_title="API Monitor", page_icon="📡", layout="wide")
st.title("📡 Website / API Response Monitor")

# ---------------- Sidebar: configuration ----------------
st.sidebar.header("Configuration")
source = st.sidebar.radio("Endpoint source", ["config.json", "Upload JSON", "Edit manually"])

config = None
try:
    if source == "config.json":
        config = load_config("config.json")
    elif source == "Upload JSON":
        up = st.sidebar.file_uploader("Upload config JSON", type="json")
        if up:
            config = json.load(up)
            validate_config(config)
            config["settings"] = {**DEFAULT_SETTINGS, **config.get("settings", {})}
    else:
        default_df = pd.DataFrame([
            {"name": "Google", "url": "https://www.google.com", "expected_status": 200, "timeout": 5},
        ])
        edited = st.sidebar.data_editor(default_df, num_rows="dynamic", use_container_width=True)
        config = {"endpoints": edited.dropna(subset=["name", "url"]).to_dict("records"),
                  "settings": dict(DEFAULT_SETTINGS)}
        validate_config(config)
except (ConfigError, json.JSONDecodeError) as e:
    st.sidebar.error(f"Config problem: {e}")
    config = None

if config:
    config["settings"]["slow_threshold_ms"] = st.sidebar.number_input(
        "Slow threshold (ms)", 100, 30000, int(config["settings"]["slow_threshold_ms"]))
    config["settings"]["default_timeout"] = st.sidebar.number_input(
        "Default timeout (s)", 1, 60, int(config["settings"]["default_timeout"]))

# ---------------- Main: run checks ----------------
if config and st.button("▶ Run monitoring check", type="primary"):
    with st.spinner("Checking endpoints..."):
        results = run_checks(config)
        csv_path = save_csv(results)
    st.session_state["results"] = results
    st.session_state["csv_path"] = csv_path
    print_console_report(results)  # also appears in the terminal

if "results" in st.session_state:
    results = st.session_state["results"]
    s = summarize(results)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Endpoints", s["total"])
    c2.metric("Availability", f"{s['availability_pct']}%")
    c3.metric("Avg response", f"{s['avg_response_ms']} ms" if s["avg_response_ms"] else "-")
    c4.metric("Failures", s["counts"]["DOWN"] + s["counts"]["TIMEOUT"] + s["counts"]["ERROR"])

    df = pd.DataFrame(results)

    def colour(val):
        return {"UP": "background-color:#c8f7c5", "SLOW": "background-color:#fff3b0",
                "DOWN": "background-color:#f7c5c5", "TIMEOUT": "background-color:#f7c5c5",
                "ERROR": "background-color:#f7c5c5"}.get(val, "")

    st.dataframe(df.style.map(colour, subset=["status"]), use_container_width=True)

    chart_df = df.dropna(subset=["response_time_ms"]).set_index("name")["response_time_ms"]
    if not chart_df.empty:
        st.subheader("Response time (ms)")
        st.bar_chart(chart_df)

    st.download_button("⬇ Download CSV report", df.to_csv(index=False),
                       file_name="monitor_report.csv", mime="text/csv")
    st.caption(f"Report saved on disk: {st.session_state['csv_path']}  |  Log: logs/monitor.log")

with st.expander("📜 View application log"):
    try:
        with open("logs/monitor.log", encoding="utf-8") as f:
            st.code("".join(f.readlines()[-30:]) or "Log is empty")
    except FileNotFoundError:
        st.write("No log yet.")
