
# 🛒 Customer Segmentation Using RFM Analysis & KMeans Clustering

##  Project Overview

This project focuses on customer segmentation using historical retail transaction data.  
The objective is to identify distinct customer groups based on purchasing behavior and convert raw transactional data into meaningful business insights.

Using the RFM framework (Recency, Frequency, Monetary)** along with **KMeans clustering**, customers are segmented into actionable groups such as high-value customers, loyal customers, regular customers, and at-risk customers.


##  Business Problem

Businesses often struggle to:
- Identify their most valuable customers
- Retain customers who are slowly becoming inactive
- Allocate marketing budgets efficiently

This project answers key business questions:
- Who are the top revenue-generating customers?
- Which customers are at risk of churn?
- How can customers be grouped based on behavior rather than assumptions?



## Dataset Description

- Dataset: Online Retail Transactions
- Format: Excel
- Records: ~525,000 transactions
- Time Period: 2009 – 2010

### Key Columns
- Invoice
- InvoiceDate
- Customer ID
- Quantity
- Price
- Country



##  Data Cleaning & Preprocessing

The following steps were performed:

- Converted InvoiceDate to datetime format
- Filled missing product descriptions with "Not Specified"
- Removed rows with missing Customer ID (treated as guest users)
- Removed invalid records with negative quantity or price
- Saved the cleaned dataset for reproducibility

 **Saved File**:  
online_retail_cleaned.csv


##  RFM Feature Engineering

Each customer was evaluated using the RFM framework:

- Recency → Days since last purchase  
- Frequency → Number of unique invoices  
- Monetary → Total amount spent  

A reference date was set as one day after the latest invoice date to calculate recency accurately.

**Saved File**:  
RFM_table.csv



##  Feature Scaling

Since RFM values exist on different scales,(StandardScaler) was applied to normalize:
- Recency
- Frequency
- Monetary

This ensures unbiased clustering.



##  Clustering Methodology

### Algorithm Used
- KMeans Clustering

### Choosing Optimal Clusters
- Used the Elbow Method
- Tested cluster sizes from (k = 1 to 10)
- Optimal number of clusters selected: (4)



## Customer Segment Naming

Clusters were mapped to meaningful business segments:

- Champions – Recent, frequent, and high-spending customers  
- Loyal High-Value Customers – Consistent and valuable buyers  
- Regular Customers – Average engagement and spending  
- At-Risk Customers – Long inactivity and low engagement  

📁 **Saved File**:  
customer_segment.csv


## Visualizations

The following plots were created and saved:

### 1️. Frequency VS Monetary
- Highlights high-frequency, high-spending customers
- Helps identify revenue drivers

### 2️. Recency VS Monetary
- Identifies customers drifting toward inactivity
- Useful for churn prevention strategies

📁 **Saved Visuals**:
- rfm_frequency_monetary.png
- rfm_recency_monetary.png

---

## Key Business Insights

- A small group of customers contributes a disproportionately high share of revenue
- Many customers fall into low-frequency, low-monetary segments
- Champions and loyal customers should be prioritized for retention and rewards
- At-risk customers require re-engagement strategies such as discounts or reminders

---

## Tech Stack

- Python  
- Pandas,   
- Matplotlib, Seaborn  
- Scikit-learn  
- Jupyter Notebook  
- Git and Github



## Project 

├── data/
|    online_retail.xlsx
│    online_retail_cleaned.csv
│    RFM_table.csv
│    customer_segment.csv
│
├── visuals/
│    rfm_frequency_monetary.png
│    rfm_recency_monetary.png
│
├── notebook/
│    customer_segmentation.ipynb
│
├── requirements.txt
├── README.md


 ## Conclusion

 This project applied RFM analysis and K-Means clustering to segment customers based on purchasing behavior. The analysis identified distinct customer groups such as high-value, regular, and at-risk customers. These insights can help businesses improve customer targeting, retention strategies, and revenue optimization. The project demonstrates a practical end-to-end customer segmentation workflow using Python and machine learning.