import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Public Transport Tracker",
    page_icon="🚌",
    layout="wide"
)

st.title("🚌 Real-Time Public Transport Tracking System")
st.markdown("### Track buses in small cities")

# Read bus data
df = pd.read_csv("buses.csv")

# Display current bus status
# Dashboard

total_buses = len(df)
running_buses = len(df[df["Status"] == "Running"])
stopped_buses = len(df[df["Status"] == "Stopped"])

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Buses", total_buses)

with col2:
    st.metric("Running", running_buses)

with col3:
    st.metric("Stopped", stopped_buses)
search_bus = st.text_input("🔍 Search Bus Number")

if search_bus:
    filtered_df = df[df["Bus No"].str.contains(search_bus, case=False)]
else:
    filtered_df = df
st.dataframe(filtered_df)
# Bus selection
bus = st.selectbox("Select Bus", df["Bus No"])

selected = df[df["Bus No"] == bus]

st.write("### Bus Details")
st.write(selected)

# Driver Update Section
st.subheader("Driver Update")

bus_update = st.selectbox(
    "Select Bus to Update",
    df["Bus No"],
    key="update_bus"
)

new_location = st.text_input("Current Location")

new_status = st.selectbox(
    "Status",
    ["Running", "Stopped"]
)

if st.button("Update Bus"):
    df.loc[df["Bus No"] == bus_update, "Location"] = new_location
    df.loc[df["Bus No"] == bus_update, "Status"] = new_status

    df.to_csv("buses.csv", index=False)

    st.success("Bus updated successfully!")