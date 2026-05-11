import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("💰 Dynamic Pricing Engine")

# Load Dataset
data = pd.read_csv("Dataset/dynamic_pricing.csv")

# Dataset Preview
st.subheader("Dataset Preview")
st.write(data.head())

# Dataset Shape
st.subheader("Dataset Shape")
st.write(data.shape)

# Pricing Information
st.subheader("Pricing Information")

st.write("📦 Total Records:", len(data))
st.write("💵 Average Ride Cost:", round(data["Historical_Cost_of_Ride"].mean(), 2))
st.write("📈 Maximum Ride Cost:", round(data["Historical_Cost_of_Ride"].max(), 2))
st.write("📉 Minimum Ride Cost:", round(data["Historical_Cost_of_Ride"].min(), 2))

# Ride Cost Distribution Graph
st.subheader("Ride Cost Distribution")

fig, ax = plt.subplots(figsize=(10,5))

ax.hist(data["Historical_Cost_of_Ride"], bins=20)

plt.xlabel("Ride Cost")
plt.ylabel("Count")
plt.title("Ride Cost Distribution")

st.pyplot(fig)

# Vehicle Type Pricing
st.subheader("Vehicle Type Average Cost")

vehicle_price = data.groupby("Vehicle_Type")["Historical_Cost_of_Ride"].mean()

fig2, ax2 = plt.subplots(figsize=(10,5))

vehicle_price.plot(kind="bar", ax=ax2)

plt.xlabel("Vehicle Type")
plt.ylabel("Average Ride Cost")
plt.title("Average Cost by Vehicle Type")

st.pyplot(fig2)