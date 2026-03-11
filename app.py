import streamlit as st

import pandas as pd

import plotly.graph_objects as go

import plotly.express as px



st.set_page_config(page_title="Financial Reporting Dashboard", layout="wide")



st.title("📊 Financial Reporting Automation Framework")

st.markdown("Dynamic Multi-Source Stock Analytics Dashboard")



# -------------------------------------------------

# Load Data

# -------------------------------------------------



kaggle_df = pd.read_csv("data/kaggle_cleaned.csv")

yahoo_df = pd.read_csv("data/yahoo_raw.csv")



kaggle_df["Date"] = pd.to_datetime(kaggle_df["Date"])

yahoo_df["Date"] = pd.to_datetime(yahoo_df["Date"])



# -------------------------------------------------

# Sidebar Filters

# -------------------------------------------------



st.sidebar.header("Filters")



source = st.sidebar.selectbox("Select Data Source", ["Yahoo", "Kaggle"])



df = yahoo_df.copy() if source == "Yahoo" else kaggle_df.copy()



company = st.sidebar.selectbox("Select Company", df["Company"].unique())



df = df[df["Company"] == company].sort_values("Date")



min_date = df["Date"].min().date()

max_date = df["Date"].max().date()



from_date = st.sidebar.date_input(

    "From",

    value=min_date,

    min_value=min_date,

    max_value=max_date

)



to_date = st.sidebar.date_input(

    "To",

    value=max_date,

    min_value=from_date,

    max_value=max_date

)



df = df[

    (df["Date"] >= pd.to_datetime(from_date)) &

    (df["Date"] <= pd.to_datetime(to_date))

]



if df.empty:

    st.warning("No data available for selected range.")

    st.stop()



# -------------------------------------------------

# Moving Averages (Both Sources)

# -------------------------------------------------



df["MA_7"] = df["Close"].rolling(window=7).mean()

df["MA_30"] = df["Close"].rolling(window=30).mean()



# -------------------------------------------------

# KPIs

# -------------------------------------------------



latest = df.iloc[-1]



st.subheader(f"{company} Performance Overview ({source})")



if source == "Yahoo":



    previous = df.iloc[-2] if len(df) > 1 else latest

    price_change = latest["Close"] - previous["Close"]

    percent_change = (price_change / previous["Close"]) * 100 if previous["Close"] != 0 else 0



    col1, col2, col3, col4 = st.columns(4)



    col1.metric("Open", f"${latest['Open']:.2f}")

    col2.metric("High", f"${latest['High']:.2f}")

    col3.metric("Low", f"${latest['Low']:.2f}")

    col4.metric(

        "Close",

        f"${latest['Close']:.2f}",

        f"{price_change:+.2f} ({percent_change:+.2f}%)"

    )



    st.metric("Average Volume", f"{int(df['Volume'].mean()):,}")



else:  # Kaggle



    col1, col2 = st.columns(2)



    col1.metric("Latest Close", f"${latest['Close']:.2f}")

    col2.metric("Average Volume", f"{int(df['Volume'].mean()):,}")



# -------------------------------------------------

# Price Chart

# -------------------------------------------------



st.subheader("Price Analysis")



fig = go.Figure()



if source == "Yahoo":



    # Candlestick

    fig.add_trace(go.Candlestick(

        x=df["Date"],

        open=df["Open"],

        high=df["High"],

        low=df["Low"],

        close=df["Close"],

        name="Price"

    ))



else:

    # Close line for Kaggle

    fig.add_trace(go.Scatter(

        x=df["Date"],

        y=df["Close"],

        mode='lines',

        name='Close',

        line=dict(width=1)

    ))



# Moving Averages for both

fig.add_trace(go.Scatter(

    x=df["Date"],

    y=df["MA_7"],

    mode='lines',

    name='MA 7',

    line=dict(width=2, color='green')

))



fig.add_trace(go.Scatter(

    x=df["Date"],

    y=df["MA_30"],

    mode='lines',

    name='MA 30',

    line=dict(width=2, color='red')

))



fig.update_layout(

    xaxis_title="Date",

    yaxis_title="Price",

    height=500,

    margin=dict(t=50, b=50)

)



st.plotly_chart(fig, use_container_width=True)



# -------------------------------------------------

# Volume Chart

# -------------------------------------------------



st.subheader("Trading Volume")



vol_fig = px.bar(

    df,

    x="Date",

    y="Volume"

)



vol_fig.update_layout(height=300)



st.plotly_chart(vol_fig, use_container_width=True)