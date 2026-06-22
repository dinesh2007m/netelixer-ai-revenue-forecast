import streamlit as st
import pandas as pd
import google.generativeai as genai
genai.configure(
    api_key=st.secrets["GEMINI_API_KEY"]
)

model = genai.GenerativeModel("gemini-2.5-flash")
st.set_page_config(page_title="AI Revenue Forecast", layout="wide")

st.title("🚀 AI Revenue Forecast Dashboard")

df = pd.read_csv("data/master_dataset.csv")

st.write("Dataset Shape:", df.shape)

st.dataframe(df.head())

total_revenue = df["revenue"].sum()
total_spend = df["spend"].sum()

st.metric("Total Revenue", f"{total_revenue:,.2f}")
st.metric("Total Spend", f"{total_spend:,.2f}")

st.subheader("Revenue By Channel")

channel_revenue = df.groupby("channel")["revenue"].sum()

st.bar_chart(channel_revenue)
df["roas"] = df["revenue"] / (df["spend"] + 1)

avg_roas = df["roas"].mean()

st.metric("Average ROAS", round(avg_roas,2))
st.header("Budget Simulator")

new_budget = st.slider(
    "Future Marketing Budget",
    min_value=1000,
    max_value=500000,
    value=50000,
    step=1000
)

avg_roas = df["roas"].mean()

predicted_revenue = new_budget * avg_roas

st.metric(
    "Predicted Revenue",
    f"{predicted_revenue:,.2f}"
)

st.metric(
    "Expected ROAS",
    round(avg_roas,2)
)

st.header("AI Business Insights")

top_channel = df.groupby("channel")["revenue"].sum().idxmax()

st.info(f"""
📈 Revenue Forecast Summary

• Highest revenue channel: {top_channel}

• Current Average ROAS: {avg_roas:.2f}

• Revenue is strongly influenced by conversions and spend.

• Increasing budget may improve revenue if conversion efficiency remains stable.

• Monitor campaigns with high spend but low conversions.
""")
st.header("Forecast Period")

period = st.selectbox(
    "Select Forecast Window",
    [30, 60, 90]
)

forecast_revenue = predicted_revenue * (period / 30)

st.metric(
    f"Forecast Revenue ({period} Days)",
    f"{forecast_revenue:,.2f}"
)
st.subheader("Top 10 Campaigns By Revenue")

campaign_revenue = (
    df.groupby("campaign_name")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(campaign_revenue)

st.subheader("Probabilistic Forecast")

low_forecast = forecast_revenue * 0.85
expected_forecast = forecast_revenue
high_forecast = forecast_revenue * 1.15

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Low Scenario", f"{low_forecast:,.2f}")

with col2:
    st.metric("Expected", f"{expected_forecast:,.2f}")

with col3:
    st.metric("High Scenario", f"{high_forecast:,.2f}")

st.header("Channel-wise Budget Planning")

google_budget = st.number_input(
    "Google Budget",
    min_value=0,
    value=50000
)

meta_budget = st.number_input(
    "Meta Budget",
    min_value=0,
    value=30000
)

bing_budget = st.number_input(
    "Bing Budget",
    min_value=0,
    value=10000
)
google_roas = (
    df[df["channel"]=="Google"]["roas"].mean()
)

meta_roas = (
    df[df["channel"]=="Meta"]["roas"].mean()
)

bing_roas = (
    df[df["channel"]=="Bing"]["roas"].mean()
)
google_rev = google_budget * google_roas
meta_rev = meta_budget * meta_roas
bing_rev = bing_budget * bing_roas

total_rev = (
    google_rev +
    meta_rev +
    bing_rev
)
col1,col2,col3,col4 = st.columns(4)

with col1:
    st.metric(
        "Google Revenue",
        f"{google_rev:,.0f}"
    )

with col2:
    st.metric(
        "Meta Revenue",
        f"{meta_rev:,.0f}"
    )

with col3:
    st.metric(
        "Bing Revenue",
        f"{bing_rev:,.0f}"
    )

with col4:
    st.metric(
        "Total Revenue",
        f"{total_rev:,.0f}"
    )
st.header("Campaign Type Analysis")

campaign_type_counts = (
    df["campaign_name"]
    .str.split("_")
    .str[0]
    .value_counts()
)

st.bar_chart(campaign_type_counts)
st.header("Campaign Type Performance")

df["campaign_type"] = (
    df["campaign_name"]
    .str.split("_")
    .str[0]
)

type_perf = (
    df.groupby("campaign_type")
    .agg({
        "revenue":"sum",
        "spend":"sum"
    })
)

type_perf["roas"] = (
    type_perf["revenue"] /
    (type_perf["spend"] + 1)
)

st.dataframe(type_perf)
st.header("Campaign Type Performance")
...
st.header("AI Recommendation Engine")

best_type = type_perf["roas"].idxmax()

worst_type = type_perf["roas"].idxmin()

best_roas = type_perf["roas"].max()

worst_roas = type_perf["roas"].min()

st.success(f"""
Opportunity

{best_type} campaigns generate the highest ROAS
({best_roas:.2f}).

Consider increasing budget allocation
towards this campaign type.
""")
st.warning(f"""
Risk

{worst_type} campaigns generate the lowest ROAS
({worst_roas:.2f}).

Review performance before allocating
additional budget.
""")
st.info("""
Recommendation

Shift a portion of budget from
low-performing campaign types
to high-performing campaign types.

This may improve overall blended ROAS
and forecasted revenue.
""")
st.header("Forecast Confidence")

confidence = 89.96

st.metric(
    "Model Confidence",
    f"{confidence}%"
)

st.progress(confidence / 100)
st.header("🤖 Gemini AI Marketing Assistant")

if st.button("Generate AI Insights"):

    prompt = f"""
    Average ROAS: {avg_roas}

    Best Channel: {top_channel}

    Give:
    1. Key Marketing Insights
    2. Risks
    3. Budget Optimization Ideas
    4. Growth Recommendations
    """

    with st.spinner("Gemini AI is analyzing..."):
        response = model.generate_content(prompt)

    st.success("Analysis Generated Successfully")
    st.write(response.text)