from pathlib import Path
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "real-world-ai-infrastructure" / "datasets"
SOURCE_DATA = ROOT / "real-world-ai-infrastructure" / "sources"
st.set_page_config(page_title="Behind the Intelligence", page_icon="âš¡", layout="wide")
st.title("BEHIND THE INTELLIGENCE")
st.caption("The physical infrastructure of artificial intelligence | Public-source research tracker")

def load_csv(name):
    path = DATA / name
    return pd.read_csv(path).fillna("") if path.exists() else pd.DataFrame()

companies = load_csv("companies.csv")
facilities = load_csv("facilities.csv")
metrics = load_csv("resource_metrics.csv")
sources = pd.read_csv(SOURCE_DATA / "sources.csv").fillna("")
partners = load_csv("partners.csv")
models = load_csv("ai_models_and_sectors.csv")

a,b,c,d = st.columns(4)
a.metric("Companies", len(companies))
b.metric("Facilities", len(facilities))
c.metric("Metric records", len(metrics))
d.metric("Sources", len(sources))
st.warning("Research snapshot, not live telemetry. Blank values mean undisclosed or not verified â€” never zero.")

tabs = st.tabs(["Facilities","Resource metrics","Companies & partners","AI services & sectors","Sources","EEE systems"])
with tabs[0]:
    st.subheader("Facility tracker")
    if not facilities.empty:
        countries = sorted([v for v in facilities.country.unique() if v])
        selected = st.multiselect("Country", countries, default=countries)
        st.dataframe(facilities[facilities.country.isin(selected)] if selected else facilities, width="stretch", hide_index=True)
with tabs[1]:
    st.subheader("Resource metrics")
    if not metrics.empty:
        statuses = sorted(metrics.evidence_status.unique())
        chosen = st.multiselect("Evidence status", statuses, default=statuses)
        st.dataframe(metrics[metrics.evidence_status.isin(chosen)], width="stretch", hide_index=True)
with tabs[2]:
    st.subheader("Company roles")
    st.dataframe(companies, width="stretch", hide_index=True)
    st.subheader("Facility partner relationships")
    st.dataframe(partners, width="stretch", hide_index=True)
with tabs[3]:
    st.subheader("AI services and sectors")
    st.dataframe(models, width="stretch", hide_index=True)
with tabs[4]:
    st.subheader("Source register")
    st.dataframe(sources, width="stretch", hide_index=True)
with tabs[5]:
    st.subheader("Electrical engineering coverage")
    st.markdown("**Grid â†’ substation â†’ transformer â†’ MV switchgear â†’ LV distribution â†’ UPS/battery â†’ PDU â†’ rack/server**")
    st.markdown("Protection, grounding, power quality, generator systems, ATS/STS, metering, commissioning, preventive maintenance, reliability, energy efficiency and ESP32/IoT digital twin.")
    st.info("See electrical-engineering/EEE_INFRASTRUCTURE.md for the full engineering framework.")

