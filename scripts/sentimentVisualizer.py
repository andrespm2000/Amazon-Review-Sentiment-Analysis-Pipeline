import pandas as pd
from databricks import sql
import streamlit as st
import matplotlib.pyplot as plt
import os

# Databricks connection parameters
DOMAIN = os.getenv('DATABRICKS_DOMAIN')
TOKEN = os.getenv('DATABRICKS_TOKEN')
PATH = os.getenv('DATABRICKS_HTTP_PATH')

# Establish connection to Databricks SQL warehouse
connection = sql.connect(
    server_hostname=DOMAIN,
    http_path=PATH,
    access_token=TOKEN
)

# Load product and user sentiment data from Databricks tables
product_df = pd.read_sql("SELECT * FROM workspace.default.product_sentiment", connection)
user_df = pd.read_sql("SELECT * FROM workspace.default.user_sentiment", connection)

# Close the database connection
connection.close()

# Streamlit app title
st.title("Sentiment Analysis")

# --- Visualization: Average sentiment by Product ---
st.header("Average sentiment by Product")
fig1, ax1 = plt.subplots(figsize=(8, 6))
product_df_sorted = product_df.sort_values('average_sentiment', ascending=False)
ax1.barh(product_df_sorted['asin'], product_df_sorted['average_sentiment'], color='skyblue')
ax1.set_xlabel('Average Sentiment')
ax1.set_ylabel('Product')
n = len(product_df_sorted)
step = max(1, n // 20) 
ax1.set_yticks(product_df_sorted['asin'][::step])
ax1.tick_params(axis='y', labelsize=7)
plt.tight_layout()
st.pyplot(fig1)

# --- Visualization: Average sentiment distribution by User ---
st.header("Average sentiment by User Distribution")
fig2, ax2 = plt.subplots(figsize=(8, 4))
ax2.hist(user_df['average_sentiment'], bins=20, color='salmon', edgecolor='black')
ax2.set_xlabel('Average Sentiment')
ax2.set_ylabel('User Count')
st.pyplot(fig2)

# --- Visualization: Top 10 best and worst rated products ---
st.header("Top 10 best and worst rated products")
top_n = 10
col1, col2 = st.columns(2)
with col1:
    st.subheader("Best rated")
    st.bar_chart(product_df.sort_values('average_sentiment', ascending=False).head(top_n).set_index('asin')['average_sentiment'])
with col2:
    st.subheader("Worst rated")
    st.bar_chart(product_df.sort_values('average_sentiment', ascending=True).head(top_n).set_index('asin')['average_sentiment'])