import streamlit as st
import pandas as pd
from pathlib import Path

from ai_recommender import (
    generate_marketing_recommendation,
    generate_executive_summary
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="SmartSeg AI",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# CUSTOM STYLING
# ============================================================

st.markdown(
    """
    <style>

    /* -------------------- PAGE -------------------- */

    .stApp {
        background: linear-gradient(
            135deg,
            #f4f9ff 0%,
            #eef7f8 50%,
            #f8f7ff 100%
        );
    }

    .main .block-container {
        max-width: 1450px;
        padding-top: 2rem;
        padding-bottom: 2rem;
        padding-left: 4rem;
        padding-right: 4rem;
    }


    /* -------------------- GENERAL TEXT -------------------- */

    .stMarkdown p,
    .stMarkdown li,
    .stMarkdown h1,
    .stMarkdown h2,
    .stMarkdown h3,
    .stMarkdown h4,
    .stMarkdown strong {
        color: #172033 !important;
    }

    .stMarkdown p {
        font-size: 1rem;
    }


    /* -------------------- HEADER -------------------- */

    .app-title {
        font-size: 2.7rem;
        font-weight: 800;
        color: #172033;
        margin-bottom: 0.1rem;
        letter-spacing: -0.5px;
    }

    .app-subtitle {
        font-size: 1.25rem;
        font-weight: 650;
        color: #315b73;
        margin-bottom: 0.35rem;
    }

    .app-description {
        font-size: 1rem;
        color: #536273;
        margin-bottom: 1.4rem;
    }


    /* -------------------- SECTION TITLES -------------------- */

    .section-title {
        font-size: 1.35rem;
        font-weight: 750;
        color: #172033;
        margin-top: 0.7rem;
        margin-bottom: 0.7rem;
    }


    /* -------------------- SELECTBOX -------------------- */

    div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        border: 1.5px solid #b9cce0 !important;
        border-radius: 10px !important;
        min-height: 52px !important;
        box-shadow: 0 2px 8px rgba(40, 75, 110, 0.08);
    }

    div[data-baseweb="select"] * {
        color: #172033 !important;
        font-size: 1rem !important;
    }

    div[data-baseweb="select"] svg {
        fill: #315b73 !important;
        color: #315b73 !important;
    }


    /* -------------------- SELECTED SEGMENT -------------------- */

    .selected-segment {
        margin-top: 0.8rem;
        margin-bottom: 1rem;
        font-size: 1.35rem;
        font-weight: 750;
        color: #172033;
    }


    /* -------------------- KPI CARDS -------------------- */

    div[data-testid="stMetric"] {
        background: linear-gradient(
            135deg,
            #1167c9,
            #147fd2
        );
        border-radius: 12px;
        padding: 1rem 1.15rem;
        min-height: 105px;
        box-shadow: 0 5px 15px rgba(24, 88, 150, 0.18);
    }

    div[data-testid="stMetric"] label {
        color: #dff1ff !important;
        font-size: 0.9rem !important;
        font-weight: 650 !important;
    }

    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-size: 1.65rem !important;
        font-weight: 800 !important;
    }


    /* -------------------- AI SECTIONS -------------------- */

    .ai-section {
        background: rgba(255, 255, 255, 0.82);
        border: 1px solid #d7e4ee;
        border-radius: 14px;
        padding: 1.25rem 1.4rem;
        margin-top: 1rem;
        margin-bottom: 1.2rem;
        box-shadow: 0 4px 14px rgba(44, 78, 110, 0.07);
    }

    .ai-section-title {
        font-size: 1.3rem;
        font-weight: 750;
        color: #172033;
        margin-bottom: 0.25rem;
    }

    .ai-section-caption {
        color: #5a6878;
        font-size: 0.98rem;
        margin-bottom: 1rem;
    }


    /* -------------------- AI OUTPUT -------------------- */

    .ai-output {
    background: #ffffff;
    border: 1px solid #cbdce9;
    border-left: 5px solid #1686d9;
    border-radius: 10px;
    padding: 1.4rem 1.6rem;
    margin-top: 1rem;
    color: #172033 !important;
    font-size: 1.15rem !important;
    line-height: 1.75;
}

.ai-output * {
    color: #172033 !important;
    font-size: 1.15rem !important;
    line-height: 1.75 !important;
}

.ai-output h1,
.ai-output h2,
.ai-output h3,
.ai-output h4 {
    color: #172033 !important;
    font-weight: 750 !important;
    font-size: 1.25rem !important;
}

    /* -------------------- GENERATING STATUS -------------------- */

.generating-box {
    background: #e8f4ff;
    border: 1.5px solid #6bb8e8;
    border-left: 6px solid #1686d9;
    border-radius: 10px;
    padding: 14px 18px;
    margin-top: 12px;
    margin-bottom: 12px;
    color: #164a70 !important;
    font-size: 1.08rem;
    font-weight: 700;
}


    /* -------------------- SUCCESS STATUS -------------------- */

    .success-box {
        background: #e9f8ef;
        border: 1px solid #9bd6b2;
        border-left: 5px solid #22a35a;
        border-radius: 9px;
        padding: 0.8rem 1rem;
        color: #155c35 !important;
        font-size: 0.98rem;
        font-weight: 650;
        margin-top: 0.8rem;
    }


    /* -------------------- BUTTONS -------------------- */

    .stButton > button {
        width: 100%;
        min-height: 46px;
        border-radius: 9px;
        border: none;
        background: linear-gradient(
            90deg,
            #087fce,
            #1597d4
        );
        color: white !important;
        font-size: 1rem;
        font-weight: 700;
        box-shadow: 0 4px 10px rgba(16, 111, 170, 0.18);
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 6px 14px rgba(16, 111, 170, 0.25);
    }


    /* -------------------- DIVIDER -------------------- */

    hr {
        border: none;
        border-top: 1px solid #d5e1ea;
        margin: 1.4rem 0;
    }


    /* -------------------- FOOTER -------------------- */

    .footer {
        text-align: center;
        color: #687787;
        font-size: 0.9rem;
        margin-top: 1.5rem;
        padding-bottom: 0.5rem;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# LOAD CUSTOMER DATA
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "customer_segment.csv"

try:
    df = pd.read_csv(DATA_PATH)

except FileNotFoundError:
    st.error(
        f"Customer data file not found.\n\n"
        f"Expected location: {DATA_PATH}"
    )
    st.stop()


# ============================================================
# VALIDATE REQUIRED COLUMNS
# ============================================================

required_columns = [
    "Segment",
    "Recency",
    "Frequency",
    "Monetary"
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    st.error(
        "The customer dataset is missing required columns: "
        + ", ".join(missing_columns)
    )
    st.stop()


# ============================================================
# CLEAN NUMERIC COLUMNS
# ============================================================

for column in ["Recency", "Frequency", "Monetary"]:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

df = df.dropna(
    subset=[
        "Recency",
        "Frequency",
        "Monetary"
    ]
)


# ============================================================
# SESSION STATE
# ============================================================

if "executive_summary" not in st.session_state:
    st.session_state.executive_summary = None

if "action_plan" not in st.session_state:
    st.session_state.action_plan = None

if "last_segment" not in st.session_state:
    st.session_state.last_segment = "All Customers"


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="app-title">🛒 SmartSeg AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="app-subtitle">'
    'Customer Intelligence & Marketing Platform'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="app-description">'
    'Analyze customer behavior using RFM analysis and K-Means clustering, '
    'then generate focused AI-powered business insights and action plans.'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# CUSTOMER SEGMENT SELECTION
# ============================================================

st.markdown(
    '<div class="section-title">🎯 Customer Segment</div>',
    unsafe_allow_html=True
)

segments = sorted(
    df["Segment"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)

segment_options = [
    "All Customers"
] + segments


# Native Streamlit selectbox = visible dropdown arrow
selected_segment = st.selectbox(
    "Select customer segment",
    options=segment_options,
    index=0,
    key="customer_segment_selector",
    label_visibility="collapsed"
)


# ============================================================
# RESET AI RESULTS WHEN SEGMENT CHANGES
# ============================================================

if selected_segment != st.session_state.last_segment:

    st.session_state.executive_summary = None
    st.session_state.action_plan = None

    st.session_state.last_segment = selected_segment


# ============================================================
# SELECT DATA
# ============================================================

if selected_segment == "All Customers":

    analysis_data = df.copy()

else:

    analysis_data = df[
        df["Segment"].astype(str) == selected_segment
    ].copy()


# ============================================================
# SELECTED SEGMENT HEADING
# ============================================================

if selected_segment != "All Customers":

    segment_icons = {
        "Champions": "🏆",
        "Loyal High-Value Customers": "💎",
        "Regular Customers": "👥",
        "At-Risk Customers": "⚠️"
    }

    icon = segment_icons.get(
        selected_segment,
        "🎯"
    )

    st.markdown(
        f'<div class="selected-segment">'
        f'{icon} {selected_segment}'
        f'</div>',
        unsafe_allow_html=True
    )


# ============================================================
# CALCULATE METRICS
# ============================================================

customer_count = len(analysis_data)

avg_recency = analysis_data["Recency"].mean()

avg_frequency = analysis_data["Frequency"].mean()

avg_monetary = analysis_data["Monetary"].mean()


# ============================================================
# CUSTOMER OVERVIEW
# ============================================================

st.markdown(
    '<div class="section-title">📊 Customer Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "👥 Customers",
        f"{customer_count:,}"
    )

with col2:

    st.metric(
        "🔄 Avg. Recency",
        f"{avg_recency:.1f} days"
    )

with col3:

    st.metric(
        "🛒 Avg. Frequency",
        f"{avg_frequency:.1f}"
    )

with col4:

    st.metric(
        "💰 Avg. Monetary",
        f"₹{avg_monetary:,.2f}"
    )


# ============================================================
# EXECUTIVE SUMMARY
# ============================================================

st.divider()

st.markdown(
    """
    <div class="ai-section">
        <div class="ai-section-title">
            📋 Executive Summary
        </div>
        <div class="ai-section-caption">
            A concise interpretation of what this customer
            group represents based on its behavior and metrics.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

generate_summary = st.button(
    "📊 Generate Executive Summary",
    key="generate_summary",
    use_container_width=True
)

if generate_summary:

    status_placeholder = st.empty()

    status_placeholder.markdown(
        """
        <div class="generating-box">
            🤖 AI is generating the Executive Summary...
            <br>
            <small>Please wait while SmartSeg AI analyzes the customer segment.</small>
        </div>
        """,
        unsafe_allow_html=True
    )

    try:

        summary = generate_executive_summary(
            selected_segment,
            customer_count,
            avg_recency,
            avg_frequency,
            avg_monetary
        )

        st.session_state.executive_summary = summary

        # Remove generating message
        status_placeholder.empty()

    except Exception as e:

        status_placeholder.empty()

        st.error(
            f"Unable to generate executive summary: {e}"
        )


# ============================================================
# DISPLAY EXECUTIVE SUMMARY
# ============================================================

if st.session_state.executive_summary:

    st.markdown(
        """
        <div class="success-box">
            ✅ Executive Summary Generated
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="ai-output">
            {st.session_state.executive_summary}
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# AI ACTION PLAN
# ============================================================

st.divider()

st.markdown(
    """
    <div class="ai-section">
        <div class="ai-section-title">
            🚀 AI Action Plan
        </div>
        <div class="ai-section-caption">
            Practical marketing, retention, loyalty,
            cross-selling, and business-growth actions
            for the selected customer group.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

generate_action_plan = st.button(
    "🚀 Generate AI Action Plan",
    key="generate_action_plan",
    use_container_width=True
)

if generate_action_plan:

    status_placeholder = st.empty()

    status_placeholder.markdown(
        """
        <div class="generating-box">
            🤖 AI is generating the Action Plan...
            <br>
            <small>Please wait while SmartSeg AI creates the business strategy.</small>
        </div>
        """,
        unsafe_allow_html=True
    )

    try:

        recommendation = generate_marketing_recommendation(
            selected_segment,
            customer_count,
            avg_recency,
            avg_frequency,
            avg_monetary
        )

        st.session_state.action_plan = recommendation

        # Remove generating message
        status_placeholder.empty()

    except Exception as e:

        status_placeholder.empty()

        st.error(
            f"Unable to generate AI action plan: {e}"
        )


# ============================================================
# DISPLAY AI ACTION PLAN
# ============================================================

if st.session_state.action_plan:

    st.markdown(
        """
        <div class="success-box">
            ✅ AI Action Plan Generated
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
        <div class="ai-output">
            {st.session_state.action_plan}
        </div>
        """,
        unsafe_allow_html=True
    )

# ============================================================
# FOOTER
# ============================================================

st.divider()

st.markdown(
    """
    <div class="footer">
        SmartSeg AI • RFM Analysis + K-Means Clustering + Generative AI
    </div>
    """,
    unsafe_allow_html=True
)