import streamlit as st
import requests

st.set_page_config(page_title="Weather",page_icon="🌧")

st.title("🌦 Weather App")

city = st.text_input("Enter a city")

if st.button("Get weather"):
    with st.spinner("Fetching data..."):
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url)
        data = response.json()
        current = data["current_condition"][0]
        st.success("Success! Displaying weather data.")
        st.write("The temperature is " + current['temp_C'] + "°C")
        st.write("The condition is " + current['weatherDesc'][0]['value'])
                 


