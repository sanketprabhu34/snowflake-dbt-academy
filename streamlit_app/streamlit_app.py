import streamlit as st
import pandas as pd

st.set_page_config(page_title="Retail Pulse", page_icon="📈", layout="wide")
st.title("📈 Retail Pulse")
st.caption("A learning dashboard powered by a dbt-built Snowflake data mart.")

# Configure this connection using Streamlit secrets. Never hard-code credentials.
conn = st.connection("snowflake")

@st.cache_data(ttl=300)
def load_fact():
    return conn.query(
        """SELECT ORDER_DATE, ORDER_ID, PRODUCT_KEY, CUSTOMER_KEY,
                  QUANTITY, GROSS_SALES
           FROM RETAIL_ANALYTICS.MARTS.FCT_ORDER_ITEMS""",
        ttl=300,
    )

try:
    df = load_fact()
    if df.empty:
        st.info("No rows found. Complete the dbt build first.")
        st.stop()

    df["ORDER_DATE"] = pd.to_datetime(df["ORDER_DATE"])
    min_date, max_date = df["ORDER_DATE"].min().date(), df["ORDER_DATE"].max().date()
    selected = st.date_input("Order date range", value=(min_date, max_date))
    if isinstance(selected, tuple) and len(selected) == 2:
        start, end = selected
        data = df[df["ORDER_DATE"].dt.date.between(start, end)]
    else:
        data = df

    sales = float(data["GROSS_SALES"].sum())
    orders = int(data["ORDER_ID"].nunique())
    units = int(data["QUANTITY"].sum())
    a, b, c = st.columns(3)
    a.metric("Gross sales", f"${sales:,.2f}")
    b.metric("Orders", f"{orders:,}")
    c.metric("Units sold", f"{units:,}")

    st.subheader("Daily gross sales")
    daily = data.groupby(data["ORDER_DATE"].dt.date)["GROSS_SALES"].sum()
    st.line_chart(daily)

    st.subheader("Top products by sales")
    top = (data.groupby("PRODUCT_KEY", as_index=False)["GROSS_SALES"]
              .sum().sort_values("GROSS_SALES", ascending=False).head(10))
    st.bar_chart(top.set_index("PRODUCT_KEY"))

    st.subheader("Order-line detail")
    st.dataframe(data, use_container_width=True)
except Exception as exc:
    st.error("Could not query Snowflake. Check the connection secrets, role grants, and whether dbt has built the mart.")
    st.caption(str(exc))
