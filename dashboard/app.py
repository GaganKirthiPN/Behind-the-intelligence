from pathlib import Path
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "real-world-ai-infrastructure" / "datasets"
SOURCE_DATA = ROOT / "real-world-ai-infrastructure" / "sources"

st.set_page_config(page_title="Behind the Intelligence", page_icon="⚡", layout="wide")


def read_csv(folder, filename):
    path = folder / filename
    if not path.exists():
        st.warning(f"Missing data file: {path.relative_to(ROOT)}")
        return pd.DataFrame()
    try:
        # Keep every CSV field as text. This prevents mixed float/string columns
        # when a numeric field contains blank cells, which can break Streamlit's
        # Arrow serializer. Empty values remain empty, never silently zero.
        return pd.read_csv(
            path,
            encoding="utf-8-sig",
            dtype=str,
            keep_default_na=False,
            na_filter=False,
        )
    except Exception as exc:
        st.error(f"Unable to read {filename}: {exc}")
        return pd.DataFrame()


companies = read_csv(DATA, "companies.csv")
facilities = read_csv(DATA, "facilities.csv")
metrics = read_csv(DATA, "resource_metrics.csv")
partners = read_csv(DATA, "partners.csv")
models = read_csv(DATA, "ai_models_and_sectors.csv")
sources = read_csv(SOURCE_DATA, "sources.csv")

st.title("BEHIND THE INTELLIGENCE")
st.caption("The physical infrastructure of artificial intelligence | India-first, global public-source research tracker")

india_count = int((facilities["country"].str.casefold() == "india").sum()) if not facilities.empty and "country" in facilities else 0
a, b, c, d, e = st.columns(5)
a.metric("Companies", len(companies))
b.metric("Facilities", len(facilities))
c.metric("India facilities", india_count)
d.metric("Metric records", len(metrics))
e.metric("Sources", len(sources))

st.warning("Research snapshot, not live telemetry. Blank values mean undisclosed or not verified — never zero. Announced, under-construction and operational capacity are kept separate.")

tabs = st.tabs(["India first | Global", "Resource metrics", "Companies & partners", "AI services & sectors", "Sources", "EEE systems"])

with tabs[0]:
    st.subheader("AI data-centre and infrastructure facility tracker")
    if not facilities.empty:
        scope = st.radio(
            "Geographic view",
            ["India first", "Global view"],
            horizontal=True,
            help="India first is the default. Global view includes every country in the dataset.",
        )
        view = facilities[facilities["country"].str.casefold() == "india"].copy() if scope == "India first" else facilities.copy()
        if not view.empty:
            countries = sorted(view["country"].unique().tolist())
            priority = ["India", "United States"]
            countries = [x for x in priority if x in countries] + [x for x in countries if x not in priority]
            selected = st.multiselect("Filter countries", countries, default=countries)
            if selected:
                view = view[view["country"].isin(selected)]
            if "status_as_reported" in view.columns:
                statuses = sorted(view["status_as_reported"].unique().tolist())
                chosen = st.multiselect("Filter project status", statuses, default=statuses)
                if chosen:
                    view = view[view["status_as_reported"].isin(chosen)]
            st.caption(f"Showing {len(view)} facility records. Values are populated only where cited sources support them.")
            st.dataframe(view, width="stretch", hide_index=True)
        else:
            st.info("No India facility records loaded. Check the facility dataset.")
    else:
        st.info("No facility records available.")

with tabs[1]:
    st.subheader("Electricity, water, land and performance metrics")
    if not metrics.empty:
        statuses = sorted(metrics["evidence_status"].unique().tolist()) if "evidence_status" in metrics.columns else []
        chosen = st.multiselect("Evidence status", statuses, default=statuses)
        view = metrics[metrics["evidence_status"].isin(chosen)] if chosen and "evidence_status" in metrics.columns else metrics
        st.dataframe(view, width="stretch", hide_index=True)
    else:
        st.info("No resource metrics available.")

with tabs[2]:
    st.subheader("Company roles")
    st.dataframe(companies, width="stretch", hide_index=True)
    st.subheader("Facility partner relationships")
    st.dataframe(partners, width="stretch", hide_index=True)

with tabs[3]:
    st.subheader("AI services and application sectors")
    st.dataframe(models, width="stretch", hide_index=True)
    st.caption("A model or service is not assigned to a particular data centre unless a source explicitly establishes that relationship.")

with tabs[4]:
    st.subheader("Research source register")
    st.caption("Primary company and government disclosures are preferred. Publication date, URL, scope and limitations are retained.")
    st.dataframe(sources, width="stretch", hide_index=True)

with tabs[5]:
    st.subheader("Electrical engineering infrastructure")
    st.markdown("**Grid → utility substation → power transformer → MV switchgear → LV distribution → UPS and batteries → PDU / busway → rack and server**")
    st.markdown("Coverage: grid interconnection, generation and renewable integration, transformers, switchgear, protection, UPS, batteries, DG sets, ATS/STS, power quality, metering, grounding, testing, commissioning, maintenance and reliability.")
    st.info("See electrical-engineering/EEE_INFRASTRUCTURE.md for the detailed engineering framework and safe ESP32 / IoT digital-twin demonstrator.")

st.divider()
st.caption("Behind the Intelligence | Public-source research project | Copyright © 2026 Gagan Kirthi P N. All Rights Reserved.")
