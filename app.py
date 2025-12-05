import streamlit as st
import folium
from streamlit_folium import st_folium

# 1. Page Configuration
st.set_page_config(
    page_title="Geospatial Dashboard",
    layout="centered"
)

# 2. Professional Header & Description
st.title("📍 Geospatial Visualization Dashboard")
st.markdown("### Interactive Map of Key Indian Landmarks")
st.markdown("""
**Project Overview:**
This application demonstrates the integration of **Streamlit** and **Folium** for geospatial data visualization. 
The map below renders location-based markers with coordinate metadata, showcasing the ability to plot and analyze spatial data points dynamically.
""")

# --- Sidebar for Project Details ---
st.sidebar.header("Project Details")
st.sidebar.info(
    """
    **Developer:** Ritika Pandey
    **Tech Stack:** Python, Streamlit, Folium
    **Objective:** Visualize coordinates on an interactive Leaftlet map.
    """
)

# 3. Defining the Data (Using a Dictionary for structure)
locations = [
    {"name": "India Gate (Delhi)", "lat": 28.6129, "lon": 77.2295, "type": "Monument"},
    {"name": "Gateway of India (Mumbai)", "lat": 18.9220, "lon": 72.8347, "type": "Monument"}
]

# 4. Creating Map
m = folium.Map(location=[22.0, 77.0], zoom_start=5)

# 5. Adding Markers
for loc in locations:
    # Formatting the popup to look like a data card
    popup_html = f"""
    <b>Location:</b> {loc['name']}<br>
    <b>Type:</b> {loc['type']}<br>
    <b>Coordinates:</b> {loc['lat']}, {loc['lon']}
    """
    
    folium.Marker(
        location=[loc["lat"], loc["lon"]],
        popup=folium.Popup(popup_html, max_width=250),
        tooltip=loc["name"],
        icon=folium.Icon(color="blue", icon="info-sign")
    ).add_to(m)

# 6. Rendering the Map
st_folium(m, width=725)