
# 🛒 SmartSeg AI — Customer Segmentation & Marketing Intelligence

🚀 **[Try SmartSeg AI Live →](https://retailcustomersegmentation-v7hafkfchpux788dmxvimq.streamlit.app/)**

## Project Overview

SmartSeg AI is an interactive customer analytics application that combines **RFM analysis, K-Means clustering, and Generative AI** to turn retail transaction data into actionable business insights.

The project started with traditional customer segmentation and was enhanced with the **Google Gemini API** to help users quickly understand customer segments and generate practical, segment-specific marketing action plans.

The application is built with **Python and Streamlit** and is designed to bridge the gap between data analysis and business decision-making.

---

## 🎯 Business Problem

Retail businesses have large amounts of transaction data, but understanding which customers need attention and what action to take can be challenging.

SmartSeg AI helps answer:

- Which customer groups are most valuable?
- Which customers show prolonged inactivity?
- How do different customer groups behave?
- What should the business prioritize for each segment?

---

## 🔍 Approach

### 1. Data Preparation

The project uses the **Online Retail dataset**, containing approximately **525,000 transactions** from 2009–2010.

The data was cleaned by:

- Converting transaction dates to the correct format
- Handling missing values
- Removing records without Customer IDs
- Removing invalid quantity and price values
- Saving the cleaned dataset for reproducibility

### 2. RFM Analysis

Customer behavior was summarized using three metrics:

- **Recency** — Days since the customer's last purchase
- **Frequency** — Number of unique invoices
- **Monetary** — Total amount spent

### 3. Customer Segmentation

The RFM features were standardized using StandardScaler and clustered using **K-Means**.

The **Elbow Method** was used to select the optimal number of clusters, resulting in **4 customer segments**:

- 🏆 **Champions** — Recent, frequent, and high-spending customers
- 💎 **Loyal High-Value Customers** — Consistent and valuable buyers
- 👥 **Regular Customers** — Average engagement and spending
- ⚠️ **At-Risk Customers** — Customers showing prolonged inactivity and lower engagement

---

## 🤖 Generative AI Enhancement

The segmentation model was extended with the **Google Gemini API** to make the analytical results easier to understand and act upon.

For a selected customer segment, the application uses its actual segment-level RFM metrics to generate two types of AI output.

### 📋 Executive Summary

A short interpretation of the selected segment that helps users quickly understand its customer behavior and most important characteristics.

### 🚀 AI Action Plan

A practical, segment-specific action plan containing:

- Priority business objective
- 3 recommended actions
- 2 campaign ideas
- 4 KPIs to monitor

The AI layer is designed to complement the analytical model rather than replace it.

In simple terms:

> **RFM + K-Means answers "Who are these customers?"**

> **Generative AI helps answer "What should the business do next?"**

---

## 🖥️ Interactive Dashboard

The application is built using **Streamlit** and allows users to select a customer segment and explore its key metrics.

![SmartSeg AI Dashboard](visuals/smartseg_ai_dashboard.png)

### Dashboard includes:

- Customer count
- Average Recency
- Average Frequency
- Average Monetary Value
- AI-generated Executive Summary
- AI-generated Marketing Action Plan

---

## 💡 Key Business Insights

The segmentation highlights meaningful differences in customer engagement and spending behavior.

For example:

- **Champions** represent highly engaged customers who are important for continued retention and loyalty.
- **Regular Customers** provide an opportunity to increase purchase frequency and customer value.
- **At-Risk Customers** show prolonged inactivity and require focused re-engagement efforts.

The AI layer uses these segment characteristics to help translate analytical findings into practical business actions.

---

## 🛠️ Tech Stack

### Data & Machine Learning

- Python
- Pandas
- NumPy
- Scikit-learn
- RFM Analysis
- K-Means Clustering

### Visualization

- Matplotlib
- Seaborn

### Generative AI

- Google Gemini API
- Google GenAI Python SDK
- Prompt Engineering

### Application

- Streamlit

### Development

- Jupyter Notebook
- Git & GitHub

---

## 📁 Project Structure

```text
SmartSeg AI/
│
├── app/
│   ├── app.py
│   ├── ai_recommender.py
│   └── prompts.py
│
├── data/
│   ├── online_retail.xlsx
│   ├── online_retail_cleaned.csv
│   ├── RFM_table.csv
│   └── customer_segment.csv
│
├── notebook/
│   └── customer_segmentation.ipynb
│
├── visuals/
│   ├── rfm_frequency_monetary.png
│   ├── rfm_recency_monetary.png
│   └── smartseg_ai_dashboard.png
│
├── .gitignore
├── requirements.txt
└── README.md
