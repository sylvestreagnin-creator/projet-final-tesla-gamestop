# Installer d'abord : pip install yfinance beautifulsoup4 lxml html5lib plotly


# ============================================================
# Projet final : Tesla et GameStop, cours de l'action vs revenus
# ============================================================
import yfinance as yf
import pandas as pd
import requests
from io import StringIO
from bs4 import BeautifulSoup
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ============================================================
# Question 1 : Utilisez yfinance pour extraire des données sur les actions (Tesla)
# ============================================================
tesla = yf.Ticker("TSLA")
tesla_data = tesla.history(period="max")
tesla_data.reset_index(inplace=True)
tesla_data.head()

# ============================================================
# Question 2 : Utilisez Webscraping pour extraire des données sur les revenus de Tesla
# ============================================================
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm"
html_data = requests.get(url).text
tesla_revenue = pd.read_html(StringIO(html_data), match="Tesla Quarterly Revenue")[0]
tesla_revenue = tesla_revenue.iloc[:, :2]
tesla_revenue.columns = ["Date", "Revenue"]
tesla_revenue["Revenue"] = tesla_revenue["Revenue"].astype(str).str.replace(r"[$,]", "", regex=True)
tesla_revenue = tesla_revenue[tesla_revenue["Revenue"].notna() & (tesla_revenue["Revenue"] != "") & (tesla_revenue["Revenue"] != "nan")]
tesla_revenue.tail()

# ============================================================
# Question 3 : Utilisez yfinance pour extraire des données boursières (GameStop)
# ============================================================
gme = yf.Ticker("GME")
gme_data = gme.history(period="max")
gme_data.reset_index(inplace=True)
gme_data.head()

# ============================================================
# Question 4 : Utilisez Webscraping pour extraire des données sur les revenus de GME
# ============================================================
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/stock.html"
html_data_2 = requests.get(url).text
gme_revenue = pd.read_html(StringIO(html_data_2), match="GameStop Quarterly Revenue")[0]
gme_revenue = gme_revenue.iloc[:, :2]
gme_revenue.columns = ["Date", "Revenue"]
gme_revenue["Revenue"] = gme_revenue["Revenue"].astype(str).str.replace(r"[$,]", "", regex=True)
gme_revenue = gme_revenue[gme_revenue["Revenue"].notna() & (gme_revenue["Revenue"] != "") & (gme_revenue["Revenue"] != "nan")]
gme_revenue.tail()

# ============================================================
# Fonction make_graph
# ============================================================
def make_graph(stock_data, revenue_data, stock):
    stock_data = stock_data.copy()
    revenue_data = revenue_data.copy()
    stock_data["Date"] = pd.to_datetime(stock_data["Date"]).dt.tz_localize(None)
    revenue_data["Date"] = pd.to_datetime(revenue_data["Date"])
    fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                        subplot_titles=("Historical Share Price", "Historical Revenue"),
                        vertical_spacing=.3)
    stock_data_specific = stock_data[stock_data["Date"] <= "2021-06-14"]
    revenue_data_specific = revenue_data[revenue_data["Date"] <= "2021-04-30"]
    fig.add_trace(go.Scatter(x=stock_data_specific["Date"],
                             y=stock_data_specific["Close"].astype("float"),
                             name="Share Price"), row=1, col=1)
    fig.add_trace(go.Scatter(x=revenue_data_specific["Date"],
                             y=revenue_data_specific["Revenue"].astype("float"),
                             name="Revenue"), row=2, col=1)
    fig.update_xaxes(title_text="Date", row=1, col=1)
    fig.update_xaxes(title_text="Date", row=2, col=1)
    fig.update_yaxes(title_text="Price ($US)", row=1, col=1)
    fig.update_yaxes(title_text="Revenue ($US Millions)", row=2, col=1)
    fig.update_layout(showlegend=False, height=900, title=stock,
                      xaxis_rangeslider_visible=True)
    fig.show()

# ============================================================
# Question 5 : Tracer le graphique de l'action Tesla
# ============================================================
make_graph(tesla_data, tesla_revenue, "Tesla")

# ============================================================
# Question 6 : Tracer le graphique des actions de GameStop
# ============================================================
make_graph(gme_data, gme_revenue, "GameStop")
