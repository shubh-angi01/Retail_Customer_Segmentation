import streamlit as st
import pandas as pd
from pathlib import Path

from ai_recommender import (
    generate_marketing_recommendation,
    generate_executive_summary
)


# =================================================
# PAGE CONFIGURATION
# =================================================

st.set_page_config(
    page_title="SmartSeg AI",
    page_icon="🛒",
    layout="wide"
)


# =================================================
# LOAD CUSTOMER DATA
# =================================================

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


# =================================================
# HEADER
# =================================================

st.title("🛒 SmartSeg AI")

st.markdown(
    "### Customer Intelligence & Marketing Platform"
)

st.write(
    "Analyze customer behavior using RFM analysis and "
    "K-Means clustering, then generate AI-powered "
    "business insights and action plans."
)

st.divider()


# =================================================
# SEGMENT SELECTION
# =================================================

st.markdown("### 🎯 Select Customer Segment")

segments = sorted(
    df["Segment"].dropna().unique()
)

selected_segment = st.selectbox(
    "Choose a segment to analyze",
    segments,
    label_visibility="collapsed"
)


# =================================================
# SEGMENT ICON
# =================================================

segment_icons = {
    "Champions": "🏆",
    "Loyal High-Value Customers": "💎",
    "Regular Customers": "👥",
    "At-Risk Customers": "⚠️"
}

segment_icon = segment_icons.get(
    selected_segment,
    "🎯"
)

st.markdown(
    f"## {segment_icon} {selected_segment}"
)


# =================================================
# FILTER SELECTED SEGMENT
# =================================================

segment_data = df[
    df["Segment"] == selected_segment
]


# =================================================
# CALCULATE SEGMENT METRICS
# =================================================

customer_count = len(segment_data)

avg_recency = segment_data["Recency"].mean()

avg_frequency = segment_data["Frequency"].mean()

avg_monetary = segment_data["Monetary"].mean()


# =================================================
# SEGMENT OVERVIEW
# =================================================

st.markdown("### 📊 Segment Overview")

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


# =================================================
# EXECUTIVE SUMMARY
# =================================================

st.divider()

st.markdown("### 📋 Executive Summary")

st.caption(
    "A concise interpretation of what this customer "
    "segment represents."
)

if st.button(
    "📊 Generate Executive Summary",
    use_container_width=True
):

    with st.spinner(
        "Generating executive summary..."
    ):

        try:

            summary = generate_executive_summary(
                selected_segment,
                customer_count,
                avg_recency,
                avg_frequency,
                avg_monetary
            )

            st.success(
                "Executive Summary Generated!"
            )

            st.markdown(summary)

        except Exception as e:

            st.error(
                f"Something went wrong: {e}"
            )


# =================================================
# AI ACTION PLAN
# =================================================

st.divider()

st.markdown("### 🚀 AI Action Plan")

st.caption(
    "Prioritized business actions, campaign ideas, "
    "and measurable KPIs for the selected segment."
)

if st.button(
    "🚀 Generate AI Action Plan",
    use_container_width=True
):

    with st.spinner(
        "Analyzing segment and generating action plan..."
    ):

        try:

            recommendation = (
                generate_marketing_recommendation(
                    selected_segment,
                    customer_count,
                    avg_recency,
                    avg_frequency,
                    avg_monetary
                )
            )

            st.success(
                "AI Action Plan Generated!"
            )

            st.markdown(recommendation)

        except Exception as e:

            st.error(
                f"Something went wrong: {e}"
            )


# =================================================
# FOOTER
# =================================================

st.divider()

st.caption(
    "SmartSeg AI • RFM Analysis + K-Means + "
    "Generative AI"
)