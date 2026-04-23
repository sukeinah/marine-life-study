import streamlit as st
from energy import calculate_monthly_energy
from totalCost import calculate_cost, calculate_co2_emission

price_kwh = 18 #Halalah

st.title("Monthly energy Cost Calculator Per Device - KSA")

st.caption(f"Electricity price: {price_kwh} halalah per kWh")

power = st.number_input("Power of Device (Watts)", min_value=0.0)
hours = st.number_input("Hours Used Per Day", min_value=0.0)

if st.button("Calculate"):
    e = calculate_monthly_energy(power, hours)
    c = calculate_cost(e, price_kwh)
    co2 = calculate_co2_emission(e)

    st.success(f"Monthly Energy:{e:.2f} kW/h")
    st.success(f"Monthly Cost:{c:.2f} SAR")
    st.success(f"CO2 Emission:{co2:.2f} kg")
    