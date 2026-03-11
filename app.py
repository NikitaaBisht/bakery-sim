import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px

# 1. UI Setup
st.set_page_config(page_title="BrotHaus Tycoon", page_icon="🥨", layout="wide")
st.title("🥨 BrotHaus Bakery Tycoon")
st.markdown("### Goal: Reach ₹4,00,000 in Revenue to become a Master Baker!")

# 2. Sidebar Controls (The "Game Controller")
st.sidebar.header("🕹️ Management Console")
cust_rate = st.sidebar.slider("Arrival Rate (Cust/Hr)", 5, 50, 15)
p_price = st.sidebar.number_input("Pretzel Price (₹)", 30, 150, 60)
b_price = st.sidebar.number_input("Bread Price (₹)", 100, 300, 180)
c_price = st.sidebar.number_input("Cake Price (₹)", 150, 500, 220)

st.sidebar.markdown("---")
festival = st.sidebar.toggle("🥨 ACTIVATE PRETZEL FESTIVAL")
weather = st.sidebar.selectbox("Current Weather", ["Sunny (Normal)", "Rainy (Half Customers)", "Holiday (1.5x Boost)"])

# 3. Game Logic
if st.button("🚀 RUN 100-DAY BUSINESS SIMULATION", type="primary", use_container_width=True):
    weather_map = {"Sunny (Normal)": 1.0, "Rainy (Half Customers)": 0.5, "Holiday (1.5x Boost)": 1.5}
    DAYS = 100
    all_sales = []
    
    for d in range(DAYS):
        for h in range(8, 20):
            rate = cust_rate * weather_map[weather]
            if 12 <= h < 14: rate *= 1.4 # Lunch Peak
            
            customers = np.random.poisson(rate)
            probs = [0.70, 0.18, 0.12] if festival else [0.50, 0.30, 0.20]
            
            for _ in range(customers):
                item = np.random.choice(['Pretzel', 'Bread', 'Cake Slice'], p=probs)
                price = p_price if item == 'Pretzel' else (b_price if item == 'Bread' else c_price)
                all_sales.append({'Hour': h, 'Product': item, 'Revenue': price})

    df = pd.DataFrame(all_sales)
    total_rev = df['Revenue'].sum()
    avg_daily = total_rev / DAYS

    # 4. Metrics Display
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Revenue", f"₹{total_rev:,.0f}")
    col2.metric("Daily Avg", f"₹{avg_daily:,.0f}")
    
    # 5. Gamification (The Win Condition)
    if total_rev >= 400000:
        st.success("🏆 MASTER BAKER STATUS ACHIEVED!")
        st.balloons()
    elif total_rev >= 250000:
        st.info("🥈 PROFESSIONAL CHEF STATUS")
    else:
        st.warning("🥉 KITCHEN ASSISTANT - Try a different price strategy!")

    # 6. Visuals
    fig_line = px.line(df.groupby('Hour')['Revenue'].sum().reset_index(), x='Hour', y='Revenue', title="Hourly Revenue Spike", color_discrete_sequence=['brown'])
    fig_pie = px.pie(df, names='Product', title="Which Product made you rich?", hole=0.4)
    
    c_left, c_right = st.columns(2)
    c_left.plotly_chart(fig_line, use_container_width=True)
    c_right.plotly_chart(fig_pie, use_container_width=True)