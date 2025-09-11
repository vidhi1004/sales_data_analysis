# 📈 Sales Data Analysis Dashboard

This project is a comprehensive sales data analysis dashboard built with Streamlit. It visualizes key performance indicators (KPIs) and trends from the "Superstore" dataset. The application allows users to interact with the data, filter by date range, and explore various aspects of sales, profit, and customer behavior.

## ✨ Features

- **Interactive KPI Dashboards**: View key metrics like total sales, profit, and orders.
- **Data Filtering**: Analyze data within a specific date range using an interactive slider.
- **Geographical Analysis**: Visualize sales distribution by state on a map.
- **Detailed Breakdowns**: Explore sales and profit by region, category, and sub-category.
- **Monthly Sales Trends**: A time-series analysis of sales performance.

## 🛠️ Setup and Installation

Follow these steps to set up and run the project locally.

### 1. Prerequisites

- Python 3.8 or higher

### 2. Clone the Repository

```bash
git clone <your-repo-url>
cd sales_data_analysis
```

### 3. Create `requirements.txt`

Create a file named `requirements.txt` and add the following libraries:

```
streamlit
pandas
plotly.express
```

### 4. Install Dependencies

Install the required Python libraries using pip:

```bash
pip install -r requirements.txt
```

### 5. Run the Application

Launch the Streamlit application by running the following command in your terminal:

```bash
streamlit run app.py
```

Open your web browser and navigate to the local URL provided by Streamlit (usually `http://localhost:8501`).

## 📁 Project Structure

```
.
├── .gitignore
├── app.py             # Main Streamlit application file
├── analysis.py        # Core data analysis and plotting functions
├── config.py          # Configuration settings (e.g., file paths)
├── dataloader.py      # Script for loading and preprocessing data
├── utils.py           # Utility and helper functions
└── data/
    └── Superstore.csv # The dataset used for analysis
```
