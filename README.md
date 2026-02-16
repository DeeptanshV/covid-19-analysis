# COVID-19 Data Dashboard - Streamlit Web App

This is a Streamlit web application that visualizes COVID-19 data across countries, continents, and timelines.

## 📋 Prerequisites

- Python 3.8 or higher
- The following CSV data files (must be in the same directory as app.py):
  - `covid.csv`
  - `covid_grouped.csv`
  - `coviddeath.csv`

## 🚀 Installation

1. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

   Or install packages individually:
   ```bash
   pip install streamlit pandas numpy plotly matplotlib seaborn wordcloud
   ```

## 💻 Running the App

### Method 1: Basic Run
```bash
streamlit run app.py
```

### Method 2: Run on Custom Port
```bash
streamlit run app.py --server.port 8501
```

### Method 3: Run in Browser Mode (Auto-opens browser)
```bash
streamlit run app.py --server.headless false
```

The app will automatically open in your default web browser. If it doesn't, navigate to:
- Local: `http://localhost:8501`
- Network: The URL will be displayed in the terminal

## 📊 Features

### 1. Overview Page
- Total statistics (countries, cases, tests)
- Dataset preview and statistical summary
- Top 15 countries by total cases
- Top 15 countries by total tests

### 2. Country Statistics
- Tests by continent
- Interactive scatter plots of cases by continent
- Country-level case comparisons
- Log-scale visualizations

### 3. Timeline Analysis
- Global confirmed cases over time
- Country-specific new cases timeline
- Interactive country selector
- Downloadable data tables

### 4. Death Conditions
- Condition frequency analysis
- Word cloud visualization of conditions
- Top 20 conditions associated with COVID-19 deaths

## 🎨 Navigation

Use the sidebar on the left to:
- Switch between different views
- Read about the dashboard
- Navigate through the analysis pages

## 🔧 Customization

You can modify the app by editing `app.py`:

- **Change colors**: Modify the `color_continuous_scale` parameters in plots
- **Add filters**: Add Streamlit widgets like `st.selectbox()` or `st.slider()`
- **Adjust layout**: Change `layout="wide"` to `layout="centered"` in `st.set_page_config()`
- **Add new pages**: Extend the `page` radio button options in the sidebar

## 📁 File Structure

```
your-project/
│
├── .streamlit/
│   └── config.toml         # Streamlit configuration
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── packages.txt            # System-level dependencies (for Streamlit Cloud)
├── covid.csv              # Main COVID dataset
├── covid_grouped.csv      # Grouped/timeline dataset
└── coviddeath.csv         # Death conditions dataset
```

## 🐛 Troubleshooting

### Data files not found
Ensure all three CSV files are in the same directory as `app.py`.

### Port already in use
If port 8501 is busy, specify a different port:
```bash
streamlit run app.py --server.port 8502
```

### Package installation issues
Try upgrading pip first:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### ModuleNotFoundError for matplotlib (Streamlit Cloud)
This should be fixed in the updated app.py. The app now sets matplotlib backend to 'Agg' before importing pyplot.

### Streamlit Cloud Deployment Issues
If you encounter errors on Streamlit Cloud:
1. Ensure all CSV files are uploaded to your repository
2. Make sure `requirements.txt` and `packages.txt` are in the root directory
3. Check that `.streamlit/config.toml` is included
4. The app may take 2-3 minutes to build on first deployment

## 🌐 Deployment Options

### Deploy to Streamlit Cloud (Free)
1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Deploy!

### Deploy to Heroku
1. Create a `Procfile`:
   ```
   web: streamlit run app.py --server.port $PORT
   ```
2. Deploy to Heroku following their standard Python app deployment

### Deploy to AWS/Azure/GCP
Use Docker with a Dockerfile:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

## 📝 Notes

- The app uses caching (`@st.cache_data`) to improve performance
- All visualizations are interactive (hover, zoom, pan)
- The word cloud may take a few seconds to generate

## 🤝 Contributing

Feel free to modify and enhance this dashboard:
- Add more visualizations
- Include additional datasets
- Implement filtering and search features
- Add data export functionality

---

**Enjoy exploring the COVID-19 data! 🦠📊**
