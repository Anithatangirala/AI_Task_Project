import pandas as pd
import streamlit as st

st.set_page_config(page_title="3D In-Vitro Lead Scoring", layout="wide")

def load_data() -> pd.DataFrame:
    # Hard‑coded demo data so the app always shows rows,
    # regardless of any CSV / path issues.
    data = [
        {
            "Rank": 1,
            "ProbabilityScore": 95,
            "Name": "Dr. Alice Smith",
            "Title": "Director of Safety Assessment",
            "Company": "SeriesB Biotech",
            "PersonLocation": "Cambridge, MA",
            "CompanyHQ": "Cambridge, MA",
            "Email": "alice.smith@seriesbbiotech.com",
            "LinkedInURL": "https://www.linkedin.com/in/example-alice",
            "RoleFitScore": 30,
            "CompanyFundingScore": 20,
            "TechnographicScore": 15,
            "HubLocationScore": 10,
            "ScientificIntentScore": 20,
        },
        {
            "Rank": 2,
            "ProbabilityScore": 78,
            "Name": "Dr. Bob Lee",
            "Title": "Head of Investigative Toxicology",
            "Company": "Onco3D Therapeutics",
            "PersonLocation": "Basel, Switzerland",
            "CompanyHQ": "Basel, Switzerland",
            "Email": "bob.lee@onco3d.com",
            "LinkedInURL": "https://www.linkedin.com/in/example-bob",
            "RoleFitScore": 25,
            "CompanyFundingScore": 15,
            "TechnographicScore": 15,
            "HubLocationScore": 10,
            "ScientificIntentScore": 13,
        },
        {
            "Rank": 3,
            "ProbabilityScore": 52,
            "Name": "Dr. Carol Tan",
            "Title": "Senior Scientist Toxicology",
            "Company": "StartupX Therapeutics",
            "PersonLocation": "Remote (Texas)",
            "CompanyHQ": "Boston, MA",
            "Email": "carol.tan@startupx.com",
            "LinkedInURL": "https://www.linkedin.com/in/example-carol",
            "RoleFitScore": 20,
            "CompanyFundingScore": 10,
            "TechnographicScore": 10,
            "HubLocationScore": 10,
            "ScientificIntentScore": 2,
        },
        {
            "Rank": 4,
            "ProbabilityScore": 18,
            "Name": "John Doe",
            "Title": "Research Associate",
            "Company": "BioAssist Labs",
            "PersonLocation": "Remote (Ohio)",
            "CompanyHQ": "Unknown",
            "Email": "john.doe@bioassist.com",
            "LinkedInURL": "https://www.linkedin.com/in/example-john",
            "RoleFitScore": 8,
            "CompanyFundingScore": 0,
            "TechnographicScore": 5,
            "HubLocationScore": 0,
            "ScientificIntentScore": 5,
        },
    ]
    return pd.DataFrame(data)


df = load_data()

st.title("3D In-Vitro Lead Scoring Dashboard")
st.markdown("""
This demo ranks potential leads (Directors of Toxicology, Heads of Safety, etc.) based on
role fit, funding, technology stack, geography, and scientific activity.
""")

# Debug: show how many rows are in the in‑memory demo table
st.text(f"Loaded {len(df)} demo leads (in‑memory)")

col1, col2 = st.columns([2, 1])
with col1:
    search_text = st.text_input(
        "Search by rank, name, title, company, or location",
        help="Example: 1, Alice, Director, SeriesB, Cambridge",
    )
with col2:
    min_score = st.slider("Minimum Probability Score", 0, 100, 50)

# Start from all leads, then filter by free‑text search
filtered = df.copy()

query = (search_text or "").strip()
if query:
    q = query.lower()
    mask = (
        df["Rank"].astype(str).str.contains(q, case=False, na=False)
        | df["Name"].str.contains(q, case=False, na=False)
        | df["Title"].str.contains(q, case=False, na=False)
        | df["Company"].str.contains(q, case=False, na=False)
        | df["PersonLocation"].str.contains(q, case=False, na=False)
        | df["CompanyHQ"].str.contains(q, case=False, na=False)
    )
    filtered = df[mask]

st.subheader("Ranked Leads")
show_cols = [
    "Rank",
    "ProbabilityScore",
    "Name",
    "Title",
    "Company",
    "PersonLocation",
    "CompanyHQ",
    "Email",
    "LinkedInURL",
]
existing_cols = [c for c in show_cols if c in filtered.columns]
st.dataframe(filtered[existing_cols], use_container_width=True)

with st.expander("Show raw scoring features"):
    st.dataframe(df, use_container_width=True)

st.caption("Demo only – sample data and scoring logic inspired by the prompt.")
