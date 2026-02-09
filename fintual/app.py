import streamlit as st
from portafolio import Stock, Portfolio  # ← IMPORTA tu backend

st.set_page_config(page_title="Fintual Test", layout="wide")
st.title("🚀 Fintual Portfolio Rebalancer")

# Inputs
col1, col2 = st.columns(2)
with col1:
    st.subheader("META")
    meta_qty = st.number_input("Acciones", value=100.0)
    meta_price = st.number_input("Precio", value=150.0)
with col2:
    st.subheader("AAPL")
    aapl_qty = st.number_input("Acciones", value=50.0)
    aapl_price = st.number_input("Precio", value=200.0)

target_meta = st.slider("META objetivo %", 0, 100, 40) / 100

if st.button("🔄 REBALANCEAR", type="primary"):
    # Usa TU código exacto
    meta_stock = Stock("META", meta_qty, meta_price)
    aapl_stock = Stock("AAPL", aapl_qty, aapl_price)
    
    portfolio = Portfolio([meta_stock, aapl_stock], 
                         {"META": target_meta, "AAPL": 1-target_meta})
    
    # Resultados
    total = portfolio.get_total_value()
    st.success(f"💰 Total: ${total:,.0f}")
    
    st.metric("META actual", f"{list(portfolio.get_current_weights().values())[0]:.0%}")
    st.metric("AAPL actual", f"{list(portfolio.get_current_weights().values())[1]:.0%}")
    
    plan = portfolio.rebalance()
    st.subheader("📋 Plan:")
    for symbol, (action, qty) in plan.items():
        st.write(f"**{symbol}**: {action.upper()} **{qty}** acciones")
