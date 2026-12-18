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
        # Read as strings to keep blank numeric fields blank and Arrow-safe.
        return pd.read_csv(path, encoding="utf-8-sig", dtype=str,
                           keep_default_na=False, na_filter=False)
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
        scope = st.radio("Geographic view", ["India first", "Global view"],
                         horizontal=True,
                         help="India first is the default. Global view shows every country currently represented in the database.")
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
            represented = ", ".join(sorted(facilities["country"].unique()))
            st.caption(f"Showing {len(view)} facility records. Countries currently represented: {represented}. Global view means all countries currently in this database; it does not imply worldwide completeness.")
            st.dataframe(view, width="stretch", hide_index=True,
                         column_config={
                             "source_id": st.column_config.TextColumn("Source record"),
                             "limitations": st.column_config.TextColumn("Evidence limitations", width="large"),
                             "known_workload_description": st.column_config.TextColumn("Known workload", width="large"),
                         })
        else:
            st.info("No facility records available for this selection.")
    else:
        st.info("No facility records available.")

with tabs[1]:
    st.subheader("Resource intelligence")
    st.caption("Each value is displayed with its entity boundary, reporting period, evidence classification and source. Company-wide metrics are not presented as site measurements.")
    if not metrics.empty:
        metric_view = metrics.copy()
        source_cols = [c for c in ["source_id", "title", "publication_date", "url"] if c in sources.columns]
        if source_cols and "source_id" in sources.columns:
            metric_view = metric_view.merge(sources[source_cols].drop_duplicates("source_id"), on="source_id", how="left")

        facility_names = dict(zip(facilities["facility_id"], facilities["facility_name"])) if not facilities.empty else {}
        company_names = dict(zip(companies["company_id"], companies["company_name"])) if not companies.empty else {}

        def entity_label(value):
            if value in facility_names:
                return facility_names[value]
            if value.startswith("company:"):
                return company_names.get(value.split(":", 1)[1], value)
            return value

        metric_view.insert(2, "entity_display", metric_view["entity_id"].map(entity_label))
        status_values = sorted(metric_view["evidence_status"].unique().tolist())
        statuses = st.multiselect("Evidence status", status_values, default=status_values)
        entities = sorted(metric_view["entity_display"].unique().tolist())
        chosen_entities = st.multiselect("Entity / facility", entities, default=entities)
        metric_names = sorted(metric_view["metric_name"].unique().tolist())
        chosen_metrics = st.multiselect("Metric type", metric_names, default=metric_names)
        filtered = metric_view[
            metric_view["evidence_status"].isin(statuses)
            & metric_view["entity_display"].isin(chosen_entities)
            & metric_view["metric_name"].isin(chosen_metrics)
        ].copy()

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Visible metric records", len(filtered))
        k2.metric("Confirmed", int((filtered["evidence_status"] == "CONFIRMED").sum()))
        k3.metric("Estimated", int((filtered["evidence_status"] == "ESTIMATED").sum()))
        k4.metric("Projected", int((filtered["evidence_status"] == "PROJECTED").sum()))

        display_cols = ["metric_id", "entity_display", "metric_name", "value", "unit",
                        "period_start", "period_end", "measurement_boundary",
                        "evidence_status", "title", "publication_date", "url", "limitations"]
        display_cols = [col for col in display_cols if col in filtered.columns]
        st.dataframe(filtered[display_cols], width="stretch", hide_index=True,
                     column_config={
                         "metric_id": st.column_config.TextColumn("Record ID", width="small"),
                         "entity_display": st.column_config.TextColumn("Entity / facility", width="medium"),
                         "metric_name": st.column_config.TextColumn("Metric", width="medium"),
                         "measurement_boundary": st.column_config.TextColumn("Measurement boundary", width="large"),
                         "evidence_status": st.column_config.TextColumn("Evidence status", width="small"),
                         "title": st.column_config.TextColumn("Source title", width="large"),
                         "publication_date": st.column_config.TextColumn("Published", width="small"),
                         "url": st.column_config.LinkColumn("Open source", display_text="View source"),
                         "limitations": st.column_config.TextColumn("Limitations / interpretation", width="large"),
                     })
        st.info("PROJECTED is not operational capacity; ESTIMATED is not a direct meter reading; company/programme values must not be allocated to a single facility without evidence. Empty values are undisclosed, not zero.")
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
    if not sources.empty:
        st.dataframe(sources, width="stretch", hide_index=True,
                     column_config={
                         "url": st.column_config.LinkColumn("Source URL", display_text="Open source"),
                         "limitations": st.column_config.TextColumn("Limitations", width="large"),
                         "supports": st.column_config.TextColumn("What this source supports", width="large"),
                     })
    else:
        st.info("No source records available.")

with tabs[5]:
    st.subheader("Electrical engineering infrastructure")
    st.markdown("**Grid → utility substation → power transformer → MV switchgear → LV distribution → UPS and batteries → PDU / busway → rack and server**")
    st.markdown("Coverage: grid interconnection, generation and renewable integration, transformers, switchgear, protection, UPS, batteries, DG sets, ATS/STS, power quality, metering, grounding, testing, commissioning, maintenance and reliability.")
    st.info("See electrical-engineering/EEE_INFRASTRUCTURE.md for the detailed engineering framework and safe ESP32 / IoT digital-twin demonstrator.")

st.divider()
st.caption("Behind the Intelligence | Public-source research project | Copyright © 2026 Gagan Kirthi P N. All Rights Reserved.")
