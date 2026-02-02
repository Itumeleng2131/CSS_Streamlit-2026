import streamlit as st
import pandas as pd
import numpy as np

# Title of the app
st.title("Student Profile Of a Applied Mathematics")

# Collect basic information
name = "Itumeleng Segopolo"
field = "Applied Mathematics"
unit = "Pure and Applied Analytics"
department =" Department of Mathematics and Applied Mathematics"
institution = "North-West University"

# Display basic profile information
st.header("Student Overview")
st.write(f"**Name:** {name}")
st.write(f"**Field of Research:** {field}")
st.write(f"**Unit:** {unit} ")
st.write(f"**department:** {department}")
st.write(f"**Institution:** {institution}")



st.image(
    "https://media.licdn.com/dms/image/v2/D4D03AQEHsXSOyn5Yww/profile-displayphoto-shrink_200_200/profile-displayphoto-shrink_200_200/0/1716367442753?e=2147483647&v=beta&t=4b6cZ4Wy-N7vsCrHc4crKQPZSm83hCptgm1u1FaghEE",
    caption="Itumeleng Segopolo"
)

# Add a section for publications
st.header("Publications")
uploaded_file = st.file_uploader("Upload a CSV of publications", type="csv")

if uploaded_file:
    publications = pd.read_csv(uploaded_file)
    st.dataframe(publications)

    # Add filtering for year or keyword
    keyword = st.text_input("Filter by keyword", "")
    if keyword:
        filtered = publications[
            publications.apply(lambda row: keyword.lower() in row.astype(str).str.lower().values, axis=1)
        ]
        st.write(f"Filtered Results for '{keyword}':")
        st.dataframe(filtered)
    else:
        st.write("Showing all publications")

# Add a section for visualizing publication trends
st.header("Publication Trends")
if uploaded_file:
    if "Year" in publications.columns:
        year_counts = publications["Year"].value_counts().sort_index()
        st.bar_chart(year_counts)
    else:
        st.write("The CSV does not have a 'Year' column to visualize trends.")

# Add STEM Data Section
st.header("Explore STEM Data")

# Generate dummy data
itu_data = pd.DataFrame({
    "Finite Different Schemes": ["Foward-Time Foward-Space", "Backward-Time Backward-Space", "Leapfrog", "Crank-Nicholsan", "Forward-Time Backward-Space"],
    "Error": [4.2, 1.5, 2.9, 3.4, 7.1],
    "Date": pd.date_range(start="2024-01-01", periods=5),
})

it_data = pd.DataFrame({
    "Data Analysis Coding Apps": ["MATLAB", "LATEX", "PYTHON", "C++", "C#"],
    "A_E": [-2.0, -4.6, -1.8, 0.2, -12.7],
    "Observation Date": pd.date_range(start="2024-01-01", periods=5),
})

weather_data = pd.DataFrame({
    "City": ["Rustenburg", "Zeerust", "Johannesburg", "Cape Town", "Taung"],
    "Temperature (°C)": [25, 10, -3, 15, 30],
    "Humidity (%)": [65, 70, 55, 80, 50],
    "Recorded Date": pd.date_range(start="2024-01-01", periods=5),
})

# Tabbed view for STEM data
st.subheader("STEM Data Viewer")
data_option = st.selectbox(
    "Choose a dataset to explore", 
    ["Finite Different Schemes", "Data Analysis Coding Apps", "Weather Forecast"]
)

if data_option == "Finite Different Schemes":
    st.write("### Finite Different Schemes Data")
    st.dataframe(itu_data)
    # Add widget to filter by Energy levels
    energy_filter = st.slider("Filter by error", 0.0, 10.0, (0.0, 10.0))
    filtered_ml = itu_data[
        itu_data["Error"].between(energy_filter[0], energy_filter[1])
    ]
    st.write(f"Filtered Results for Energy Range {energy_filter}:")
    st.dataframe(filtered_ml)

elif data_option == "Data Analysis Coding Apps":
    st.write("### Data Analysis Coding Apps data")
    st.dataframe(it_data)
    # Add widget to filter by Brightness
    brightness_filter = st.slider("Filter by Brightness (A_E)", -15.0, 5.0, (-15.0, 5.0))
    filtered_dl = it_data[
      it_data["A_E"].between(brightness_filter[0], brightness_filter[1])
    ]
    st.write(f"Filtered Results for Brightness Range {brightness_filter}:")
    st.dataframe(filtered_dl)

elif data_option == "Weather Forecast":
    st.write("### Weather Forecast")
    st.dataframe(weather_data)
    # Add widgets to filter by temperature and humidity
    temp_filter = st.slider("Filter by Temperature (°C)", -10.0, 40.0, (-10.0, 40.0))
    humidity_filter = st.slider("Filter by Humidity (%)", 0, 100, (0, 100))
    filtered_weather = weather_data[
        weather_data["Temperature (°C)"].between(temp_filter[0], temp_filter[1]) &
        weather_data["Humidity (%)"].between(humidity_filter[0], humidity_filter[1])
    ]
    st.write(f"Filtered Results for Temperature {temp_filter} and Humidity {humidity_filter}:")
    st.dataframe(filtered_weather)

# Add a contact section
st.header("Contact Information")
contact = "+27790883165"
email = "segopoloitumeleng011@gmail.com"
st.write(f"You can reach {name} on {contact} and email on {email}.")
