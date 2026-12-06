import streamlit as st
from snowflake.snowpark.context import get_active_session

st.set_page_config(page_title="Retail Pulse", page_icon="📈", layout="wide")
st.title("📈 Retail Pulse")
st.caption("Streamlit in Snowflake · dbt-built retail mart")

session = get_active_session()

@st.cache_data(ttl=300)
def load_fact():
    return session.sql(
        """SELECT ORDER_DATE, ORDER_ID, PRODUCT_KEY, CUSTOMER_KEY,
                  QUANTITY, GROSS_SALES
           FROM RETAIL_ANALYTICS.MARTS.FCT_ORDER_ITEMS"""
    ).to_pandas()

df = load_fact()
if df.empty:
    st.info("No rows found. Run the dbt project first.")
    st.stop()

df["ORDER_DATE"] = __import__("pandas").to_datetime(df["ORDER_DATE"])
start, end = st.date_input(
    "Order date range",
    value=(df.ORDER_DATE.min().date(), df.ORDER_DATE.max().date())
)
filtered = df[df["ORDER_DATE"].dt.date.between(start, end)]

a, b, c = st.columns(3)
a.metric("Gross sales", f"${filtered.GROSS_SALES.sum():,.2f}")
b.metric("Orders", f"{filtered.ORDER_ID.nunique():,}")
c.metric("Units sold", f"{filtered.QUANTITY.sum():,}")

st.subheader("Daily gross sales")
st.line_chart(filtered.groupby(filtered.ORDER_DATE.dt.date).GROSS_SALES.sum())
st.subheader("Top products by sales")
top = (filtered.groupby("PRODUCT_KEY", as_index=False).GROSS_SALES.sum()
       .sort_values("GROSS_SALES", ascending=False).head(10))
st.bar_chart(top.set_index("PRODUCT_KEY"))
st.subheader("Order-line detail")
st.dataframe(filtered, use_container_width=True)
