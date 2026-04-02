# deep_dive_dashboard.py

import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

# -----------------------
# 1. Load sample data
# -----------------------
# CSV ഫയൽ പാത ഇവിടെ update ചെയ്യുക
data = pd.read_csv("sales_data.csv")  

# KPIs കളെ കണക്കാക്കുന്നു
data['ConversionRate'] = data['Conversions'] / data['Visitors']
data['CustomerChurn'] = 1 - (data['ReturningCustomers'] / data['TotalCustomers'])
data['AvgOrderValue'] = data['Revenue'] / data['Orders']

# -----------------------
# 2. Cohort Analysis
# -----------------------
data['CohortMonth'] = pd.to_datetime(data['FirstPurchase']).dt.to_period('M')
cohort = data.groupby(['CohortMonth', 'Month']).agg({
    'CustomerID':'nunique'
}).reset_index()
cohort.rename(columns={'CustomerID':'ActiveCustomers'}, inplace=True)

# -----------------------
# 3. Dash App Build
# -----------------------
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Interactive Business Dashboard"),
    
    html.H2("KPI Overview"),
    html.Ul([
        html.Li(f"Average Conversion Rate: {data['ConversionRate'].mean():.2%}"),
        html.Li(f"Average Customer Churn: {data['CustomerChurn'].mean():.2%}"),
        html.Li(f"Average Order Value: ${data['AvgOrderValue'].mean():.2f}"),
    ]),
    
    html.H2("Cohort Analysis"),
    dcc.Graph(
        figure=px.line(
            cohort, x='Month', y='ActiveCustomers', color='CohortMonth',
            title="Customer Retention by Cohort"
        )
    ),
    
    html.H2("Customer Segmentation"),
    dcc.Graph(
        figure=px.scatter(
            data, x='AvgOrderValue', y='ConversionRate',
            color='CustomerSegment', size='Orders',
            title="Customer Segmentation"
        )
    )
])

if __name__ == "__main__":
    app.run(debug=True)