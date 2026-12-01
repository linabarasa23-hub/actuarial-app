import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats

st.title("Actuarial App - Lina Barasa")
st.write("Welcome to my Actuarial Science App")

# Simple Premium Calculator
st.header("Premium Calculator")
age = st.slider("Select Age", 20, 80, 30)
sum_assured = st.number_input("Sum Assured (KES)", value=1000000)

# Simple premium logic
premium = (sum_assured * 0.001) * (1 + (age-20)*0.02)
st.success(f"Estimated Annual Premium: KES {premium:,.2f}")

# Sample plot
st.header("Mortality Visualization")
x = np.linspace(20, 80, 100)
y = 0.0005 * np.exp(0.08 * (x-20))
fig, ax = plt.subplots()
ax.plot(x, y)
ax.set_xlabel("Age")
ax.set_ylabel("Mortality Rate")
st.pyplot(fig)
