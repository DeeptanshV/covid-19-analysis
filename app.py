import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib
matplotlib.use('Agg')  # Set backend before importing pyplot
import matplotlib.pyplot as plt
import streamlit as st
import plotly.graph_objs as go
import plotly.io as pio
import plotly.express as px
from wordcloud import WordCloud

# Page configuration
st.set_page_config(
    page_title="COVID-19 Data Dashboard",
    page_icon="🦠",
    layout="wide"
)

# Title and description
st.title("🦠 COVID-19 Data Analysis Dashboard")
st.markdown("An interactive dashboard for exploring COVID-19 statistics across different countries and continents.")

# Sidebar for navigation
st.sidebar.header("Navigation")
page = st.sidebar.radio(
    "Select a view:",
    ["Overview", "Country Statistics", "Timeline Analysis", "Death Conditions"]
)

# Load datasets with caching
@st.cache_data
def load_data():
    try:
        dataset1 = pd.read_csv('covid.csv')
        # Data cleaning - remove columns with many null values
        dataset1.drop(['NewCases', 'NewDeaths', 'NewRecovered'], axis=1, inplace=True)
        
        dataset2 = pd.read_csv('covid_grouped.csv')
        dataset3 = pd.read_csv('coviddeath.csv')
        
        return dataset1, dataset2, dataset3
    except FileNotFoundError as e:
        st.error(f"Error: Could not find data file. Please ensure covid.csv, covid_grouped.csv, and coviddeath.csv are in the same directory as this script.")
        st.stop()

# Load the data
try:
    dataset1, dataset2, dataset3 = load_data()
except:
    st.stop()

# PAGE 1: OVERVIEW
if page == "Overview":
    st.header("📊 Overview Statistics")
    
    # Display dataset info
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Countries", len(dataset1))
    with col2:
        st.metric("Total Cases", f"{dataset1['TotalCases'].sum():,.0f}")
    with col3:
        st.metric("Total Tests", f"{dataset1['TotalTests'].sum():,.0f}")
    
    st.subheader("Dataset Sample")
    st.dataframe(dataset1.head(10), use_container_width=True)
    
    st.subheader("Statistical Summary")
    st.dataframe(dataset1.describe(), use_container_width=True)
    
    # Top 15 Countries by Total Cases
    st.subheader("Top 15 Countries by Total Cases")
    fig1 = px.bar(
        dataset1.head(15), 
        x='Country/Region',
        y='TotalCases',
        color='TotalCases',
        height=500,
        hover_data=['Country/Region', 'Continent'],
        color_continuous_scale='Reds'
    )
    fig1.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig1, use_container_width=True)
    
    # Total Tests by Country
    st.subheader("Top 15 Countries by Total Tests")
    fig2 = px.bar(
        dataset1.head(15), 
        x='TotalTests', 
        y='Country/Region',
        color='TotalTests',
        orientation='h',
        height=500,
        hover_data=['Country/Region', 'Continent'],
        color_continuous_scale='Blues'
    )
    st.plotly_chart(fig2, use_container_width=True)

# PAGE 2: COUNTRY STATISTICS
elif page == "Country Statistics":
    st.header("🌍 Country and Continent Statistics")
    
    # Tests by Continent
    st.subheader("Total Tests by Continent")
    fig3 = px.bar(
        dataset1.head(15), 
        x='TotalTests', 
        y='Continent',
        color='TotalTests',
        orientation='h',
        height=500,
        hover_data=['Country/Region', 'Continent'],
        color_continuous_scale='Viridis'
    )
    st.plotly_chart(fig3, use_container_width=True)
    
    # Scatter plot by continent
    st.subheader("Total Cases by Continent (All Countries)")
    fig4 = px.scatter(
        dataset1, 
        x='Continent',
        y='TotalCases',
        hover_data=['Country/Region', 'Continent'],
        color='TotalCases', 
        size='TotalCases', 
        size_max=80,
        color_continuous_scale='Oranges'
    )
    st.plotly_chart(fig4, use_container_width=True)
    
    # Scatter plot with log scale
    st.subheader("Total Cases by Continent (Log Scale - Top 57 Countries)")
    fig5 = px.scatter(
        dataset1.head(57), 
        x='Continent',
        y='TotalCases',
        hover_data=['Country/Region', 'Continent'],
        color='TotalCases', 
        size='TotalCases', 
        size_max=80, 
        log_y=True,
        color_continuous_scale='Purples'
    )
    st.plotly_chart(fig5, use_container_width=True)
    
    # Country comparison
    st.subheader("Total Cases by Country (Top 100)")
    fig6 = px.scatter(
        dataset1.head(100), 
        x='Country/Region', 
        y='TotalCases',
        hover_data=['Country/Region', 'Continent'],
        color='TotalCases', 
        size='TotalCases', 
        size_max=80,
        height=600,
        color_continuous_scale='Reds'
    )
    fig6.update_layout(xaxis_tickangle=-90)
    st.plotly_chart(fig6, use_container_width=True)

# PAGE 3: TIMELINE ANALYSIS
elif page == "Timeline Analysis":
    st.header("📈 Timeline Analysis")
    
    st.subheader("Global Confirmed Cases Over Time")
    fig7 = px.bar(
        dataset2, 
        x="Date", 
        y="Confirmed", 
        color="Confirmed",
        hover_data=["Confirmed", "Date", "Country/Region"], 
        height=500,
        color_continuous_scale='Reds'
    )
    st.plotly_chart(fig7, use_container_width=True)
    
    # Country selector
    st.subheader("New Cases by Country Over Time")
    
    # Get unique countries
    countries = sorted(dataset2["Country/Region"].unique())
    selected_country = st.selectbox("Select a country:", countries, index=countries.index("US") if "US" in countries else 0)
    
    # Filter data for selected country
    df_country = dataset2.loc[dataset2["Country/Region"] == selected_country]
    
    fig8 = px.line(
        df_country,
        x="Date", 
        y="New cases", 
        height=400,
        title=f"New COVID-19 Cases in {selected_country}"
    )
    fig8.update_traces(line_color='#FF4B4B')
    st.plotly_chart(fig8, use_container_width=True)
    
    # Show data table
    with st.expander("View Data Table"):
        st.dataframe(df_country, use_container_width=True)

# PAGE 4: DEATH CONDITIONS
elif page == "Death Conditions":
    st.header("💀 COVID-19 Death Conditions Analysis")
    
    st.subheader("Dataset Sample")
    st.dataframe(dataset3.head(10), use_container_width=True)
    
    st.subheader("Condition Frequency")
    condition_counts = dataset3.groupby(["Condition"]).size().reset_index(name='Count')
    condition_counts = condition_counts.sort_values('Count', ascending=False).head(20)
    
    fig9 = px.bar(
        condition_counts,
        x='Count',
        y='Condition',
        orientation='h',
        height=600,
        title="Top 20 Conditions Associated with COVID-19 Deaths",
        color='Count',
        color_continuous_scale='Reds'
    )
    st.plotly_chart(fig9, use_container_width=True)
    
    st.subheader("Condition Word Cloud")
    st.info("Generating word cloud from condition data...")
    
    # Generate word cloud
    sentences = dataset3["Condition"].tolist()
    sentences_as_a_string = ' '.join(sentences)
    
    # Create word cloud
    fig, ax = plt.subplots(figsize=(15, 8))
    wordcloud = WordCloud(
        width=1600, 
        height=800, 
        background_color='white',
        colormap='Reds',
        relative_scaling=0.5,
        min_font_size=10
    ).generate(sentences_as_a_string)
    
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    st.pyplot(fig)

# Footer
st.sidebar.markdown("---")
st.sidebar.info(
    """
    **About this Dashboard**
    
    This dashboard visualizes COVID-19 data including:
    - Global statistics by country and continent
    - Timeline analysis of cases
    - Death condition analysis
    
    Use the navigation menu above to explore different views.
    """
)
