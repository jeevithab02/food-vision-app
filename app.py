import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Nutritionist", layout="wide")
st.title("📸 Real-Time Food Vision")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Scanner")
    img_file = st.camera_input("Scan your plate")
    
    if img_file:
        files = {"file": img_file.getvalue()}
        res = requests.post("http://localhost:8000/scan", files=files).json()
        
        st.write(f"### Detected: {res['label']}")
        st.write(f"**Confidence:** {res['confidence']:.2%}")
        st.json(res['nutrition'])

with col2:
    st.subheader("Your Progress")
    history_res = requests.get("http://localhost:8000/history").json()
    
    if history_res:
        df = pd.DataFrame(history_res)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        # Calories over time chart
        st.write("Daily Calorie Intake")
        st.line_chart(df.set_index('timestamp')['calories'])
        
        # Item frequency
        st.write("Most Logged Items")
        st.bar_chart(df['item'].value_counts())
    else:
        st.info("No logs yet. Scan some food!")