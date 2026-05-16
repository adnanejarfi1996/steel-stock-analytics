import dash
from dash import dcc, html, Input, Output, State
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Initialize app
app = dash.Dash(__name__)

# Sample data generation (replace with Crystal ERP import in production)
def generate_sample_data():
    np.random.seed(42)
    families = ['HRC', 'Quarto', 'FH', 'SKP', 'BACR', 'HDG', 'PPGI']
    grades = ['S235', 'S355', 'S460', 'DP600', 'DP800', 'TRIP800']
    
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    data = []
    
    for family in families:
        for grade in grades:
            for date in dates[::7]:  # Weekly data
                data.append({
                    'date': date,
                    'famille': family,
                    'grade': grade,
                    'stock_tonnes': np.random.randint(100, 2000),
                    'age_jours': np.random.randint(5, 180),
                    'statut': np.random.choice(['N001', 'N002', 'D001', 'D002']),
                    'codrs': np.random.choice(['OC01', 'OC02', 'OC03', 'LIBRE']),
                    'jours_vente': np.random.randint(10, 150),
                    'prix_unitaire': np.random.uniform(300, 800)
                })
    
    df = pd.DataFrame(data)
    df['classification'] = df.apply(
        lambda x: 'Reserve Fini' if (not x['statut'].startswith('N') and x['codrs'].startswith('OC')) else 'Disponible',
        axis=1
    )
    df['valeur'] = df['stock_tonnes'] * df['prix_unitaire']
    
    return df

df = generate_sample_data()

# App layout
app.layout = html.Div([
    html.Div([
        html.H1("Steel Stock Analytics Dashboard", style={'color': '#fff', 'marginBottom': 5}),
        html.P("Real-time inventory monitoring & procurement insights", style={'color': '#ccc', 'fontSize': 14})
    ], style={
        'backgroundColor': '#1a1a2e',
        'padding': '20px',
        'borderBottom': '3px solid #0f3460',
        'marginBottom': '30px'
    }),
    
    # Controls
    html.Div([
        html.Div([
            html.Label("Select Family:", fontWeight='bold'),
            dcc.Dropdown(
                id='family-dropdown',
                options=[{'label': 'All Families', 'value': 'ALL'}] + 
                        [{'label': f, 'value': f} for f in sorted(df['famille'].unique())],
                value='ALL',
                style={'width': '100%'}
            )
        ], style={'width': '30%', 'display': 'inline-block', 'marginRight': '5%'}),
        
        html.Div([
            html.Label("Select Grade:", fontWeight='bold'),
            dcc.Dropdown(
                id='grade-dropdown',
                options=[{'label': 'All Grades', 'value': 'ALL'}] + 
                        [{'label': g, 'value': g} for g in sorted(df['grade'].unique())],
                value='ALL',
                style={'width': '100%'}
            )
        ], style={'width': '30%', 'display': 'inline-block', 'marginRight': '5%'}),
        
        html.Div([
            html.Label("Classification:", fontWeight='bold'),
            dcc.Dropdown(
                id='classification-dropdown',
                options=[{'label': 'All', 'value': 'ALL'}] + 
                        [{'label': c, 'value': c} for c in df['classification'].unique()],
                value='ALL',
                style={'width': '100%'}
            )
        ], style={'width': '30%', 'display': 'inline-block'})
    ], style={'marginBottom': '30px', 'padding': '15px', 'backgroundColor': '#f8f9fa', 'borderRadius': '5px'}),
    
    # KPI Cards
    html.Div([
        html.Div([
            html.H3("Total Stock", style={'color': '#666', 'marginTop': 0}),
            html.P(id='kpi-total-stock', style={'fontSize': 28, 'fontWeight': 'bold', 'color': '#0f3460'})
        ], style={'width': '23%', 'display': 'inline-block', 'padding': '15px', 'backgroundColor': '#fff', 'border': '1px solid #ddd', 'borderRadius': '5px', 'marginRight': '2%'}),
        
        html.Div([
            html.H3("Avg Age (days)", style={'color': '#666', 'marginTop': 0}),
            html.P(id='kpi-avg-age', style={'fontSize': 28, 'fontWeight': 'bold', 'color': '#e94560'})
        ], style={'width': '23%', 'display': 'inline-block', 'padding': '15px', 'backgroundColor': '#fff', 'border': '1px solid #ddd', 'borderRadius': '5px', 'marginRight': '2%'}),
        
        html.Div([
            html.H3("Days of Supply", style={'color': '#666', 'marginTop': 0}),
            html.P(id='kpi-dos', style={'fontSize': 28, 'fontWeight': 'bold', 'color': '#f39c12'})
        ], style={'width': '23%', 'display': 'inline-block', 'padding': '15px', 'backgroundColor': '#fff', 'border': '1px solid #ddd', 'borderRadius': '5px', 'marginRight': '2%'}),
        
        html.Div([
            html.H3("Inventory Value", style={'color': '#666', 'marginTop': 0}),
            html.P(id='kpi-value', style={'fontSize': 28, 'fontWeight': 'bold', 'color': '#27ae60'})
        ], style={'width': '23%', 'display': 'inline-block', 'padding': '15px', 'backgroundColor': '#fff', 'border': '1px solid #ddd', 'borderRadius': '5px'})
    ], style={'marginBottom': '30px'}),
    
    # Charts
    html.Div([
        html.Div([
            dcc.Graph(id='stock-evolution-chart')
        ], style={'width': '48%', 'display': 'inline-block', 'marginRight': '4%'}),
        
        html.Div([
            dcc.Graph(id='age-distribution-chart')
        ], style={'width': '48%', 'display': 'inline-block'})
    ], style={'marginBottom': '30px'}),
    
    html.Div([
        html.Div([
            dcc.Graph(id='family-breakdown-chart')
        ], style={'width': '48%', 'display': 'inline-block', 'marginRight': '4%'}),
        
        html.Div([
            dcc.Graph(id='classification-breakdown-chart')
        ], style={'width': '48%', 'display': 'inline-block'})
    ]),
    
    # Data table
    html.Div([
        html.H3("Stock Details", style={'marginTop': '30px'}),
        html.Div(id='data-table', style={'marginTop': '15px'})
    ])
], style={'maxWidth': '1400px', 'margin': '0 auto', 'padding': '20px', 'fontFamily': 'Arial, sans-serif'})

# Callbacks
@app.callback(
    [Output('kpi-total-stock', 'children'),
     Output('kpi-avg-age', 'children'),
     Output('kpi-dos', 'children'),
     Output('kpi-value', 'children'),
     Output('stock-evolution-chart', 'figure'),
     Output('age-distribution-chart', 'figure'),
     Output('family-breakdown-chart', 'figure'),
     Output('classification-breakdown-chart', 'figure'),
     Output('data-table', 'children')],
    [Input('family-dropdown', 'value'),
     Input('grade-dropdown', 'value'),
     Input('classification-dropdown', 'value')]
)
def update_dashboard(family, grade, classification):
    # Filter data
    filtered_df = df.copy()
    
    if family != 'ALL':
        filtered_df = filtered_df[filtered_df['famille'] == family]
    if grade != 'ALL':
        filtered_df = filtered_df[filtered_df['grade'] == grade]
    if classification != 'ALL':
        filtered_df = filtered_df[filtered_df['classification'] == classification]
    
    # KPIs
    total_stock = f"{filtered_df['stock_tonnes'].sum():,.0f} T"
    avg_age = f"{filtered_df['age_jours'].mean():.0f}"
    dos = f"{filtered_df['jours_vente'].mean():.1f}"
    value = f"${filtered_df['valeur'].sum()/1e6:.2f}M"
    
    # Charts
    stock_evo = px.line(
        filtered_df.groupby('date')['stock_tonnes'].sum().reset_index(),
        x='date', y='stock_tonnes',
        title='Stock Evolution Over Time',
        labels={'stock_tonnes': 'Stock (Tonnes)', 'date': 'Date'}
    )
    stock_evo.update_layout(hovermode='x unified')
    
    age_dist = px.histogram(
        filtered_df, x='age_jours', nbins=30,
        title='Age Distribution',
        labels={'age_jours': 'Age (Days)', 'count': 'Number of Items'},
        color_discrete_sequence=['#0f3460']
    )
    
    family_breakdown = px.pie(
        filtered_df.groupby('famille')['stock_tonnes'].sum().reset_index(),
        values='stock_tonnes', names='famille',
        title='Stock by Family'
    )
    
    class_breakdown = px.pie(
        filtered_df.groupby('classification')['stock_tonnes'].sum().reset_index(),
        values='stock_tonnes', names='classification',
        title='Stock by Classification'
    )
    
    # Data table
    table_data = filtered_df.nlargest(10, 'stock_tonnes')[
        ['date', 'famille', 'grade', 'stock_tonnes', 'age_jours', 'jours_vente', 'classification']
    ].copy()
    
    table_html = html.Table([
        html.Thead(html.Tr([html.Th(col) for col in table_data.columns])),
        html.Tbody([
            html.Tr([html.Td(str(val)) for val in row])
            for row in table_data.values
        ])
    ], style={
        'width': '100%', 'borderCollapse': 'collapse',
        'border': '1px solid #ddd'
    })
    
    return total_stock, avg_age, dos, value, stock_evo, age_dist, family_breakdown, class_breakdown, table_html

if __name__ == '__main__':
    app.run_server(debug=True, port=8050)
