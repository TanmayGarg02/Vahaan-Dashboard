# 📊 Vahaan Data Dashboard

An **interactive Streamlit dashboard** for analyzing **vehicle registration trends in India**.  
This tool processes official CSV files, reshapes the data, and provides **visual insights** like line charts, bar charts, pie charts, and heatmaps.

---

## ⚙️ Setup Instructions

1. **Clone this repository**
   ```bash
   git clone https://github.com/TanmayGarg02/Vahaan-Dashboard.git
   cd Vahaan-Dashboard
   pip install -r requirements.txt
   streamlit run dashboard.py

Project Structure:

Vahaan-Dashboard/
│── data_csv/           # Folder containing CSV files
│── data_loader.py      # Loads & reshapes CSV data
│── dashboard.py        # Main Streamlit dashboard
│── requirements.txt    # Dependencies
│── README.md           # Documentation

🚀 Current Features
Interactive filters for manufacturers and years

Visualizations:

📈 Line Chart → Registrations over time

🥧 Pie Chart → Market share by manufacturer

🏭 Bar Chart → Manufacturer comparison by year


📦 Requirements
Python 3.9+

Streamlit

Pandas

Plotly


🙌 Acknowledgements
Data source: Vahaan vehicle registration dataset

Built with Streamlit and Plotly



