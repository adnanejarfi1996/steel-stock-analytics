# Steel Stock Analytics Dashboard

Industrial steel inventory management dashboard built with **Dash** and **Plotly** for real-time stock monitoring, age analysis, and procurement decision support.

## Overview

An automated analytics platform designed for mid-scale steel manufacturing operations, tracking inventory across multiple product families (coils, slabs, finished goods) with dynamic aging logic, reserve classification, and supplier performance metrics.

**Key Metrics:**
- Real-time stock visibility across 6+ product families
- Automated age bracket calculations with quotation-based logic
- Reserve vs. available inventory segmentation
- Age-weighted analytics for procurement optimization

## Features

### Dashboard Sections
- **Stock Evolution**: Time-series tracking by family and grade
- **Age Bracket Analysis**: Dynamic aging with suspended quotation handling
- **Reserve Classification**: Intelligent categorization (Reserve Fini, Disponible, etc.)
- **Procurement Insights**: Stock-to-forecast ratios, days-of-supply metrics
- **Alert Panels**: Critical stock levels, overstocked items, aging alerts

### Data Pipeline
- **Crystal ERP Integration**: Automated extraction and transformation
- **Dynamic Calculations**: Real-time age logic, quotation status tracking
- **Data Validation**: Automatic error detection and correction
- **Export Capabilities**: Excel output for committee reports

## Tech Stack

- **Backend**: Python 3.8+ (Pandas, NumPy)
- **Dashboard**: Dash, Plotly, Plotly Express
- **Data**: Excel (openpyxl), CSV
- **Deployment**: Network share, local/cloud compatible

## Project Structure

```
steel-stock-analytics/
├── README.md
├── requirements.txt
├── dashboard/
│   ├── app.py              # Main Dash application
│   ├── callbacks.py        # Interactive callbacks
│   ├── layouts.py          # Page structure
│   └── figures.py          # Chart generation
├── pipeline/
│   ├── crystal_export.py   # ERP data import
│   ├── transforms.py       # Data transformations
│   ├── calculations.py     # Business logic (age, quotations, etc.)
│   └── validators.py       # Data validation rules
├── config/
│   ├── settings.py         # Global configuration
│   └── column_mapping.py   # Field mappings
├── data/
│   ├── sample_data.csv     # Example dataset
│   └── templates/          # Excel export templates
└── tests/
    └── test_calculations.py
```

## Installation

### Requirements
- Python 3.8+
- pip or conda

### Setup

```bash
# Clone repository
git clone https://github.com/yourusername/steel-stock-analytics.git
cd steel-stock-analytics

# Install dependencies
pip install -r requirements.txt

# Run dashboard
python dashboard/app.py

# Access at http://localhost:8050
```

## Usage

### Basic Dashboard Launch
```python
from dashboard.app import app
app.run_server(debug=False, port=8050)
```

### Data Pipeline
```python
from pipeline.crystal_export import load_crystal_data
from pipeline.transforms import transform_crystal_to_dashboard
from pipeline.calculations import calculate_age_brackets

# Load data
raw_data = load_crystal_data('data/crystal_export.csv')

# Transform
dashboard_data = transform_crystal_to_dashboard(raw_data)

# Enrich with calculations
enriched_data = calculate_age_brackets(dashboard_data)

# Export
enriched_data.to_excel('output/stock_report.xlsx')
```

## Configuration

Edit `config/settings.py` to customize:
- Product families and their characteristics
- Age bracket thresholds (S, S-1, S-2, etc.)
- Reserve classification rules
- Alert thresholds

```python
AGE_BRACKETS = {
    'S': {'min': 0, 'max': 30},
    'S-1': {'min': 31, 'max': 90},
    'S-2': {'min': 91, 'max': 180},
    'Ancient': {'min': 181, 'max': None}
}

RESERVE_RULES = {
    'reserve_fini': "statut NOT LIKE 'N%' AND codrs LIKE 'OC%'",
    'disponible': "statut LIKE 'N%'"
}
```

## Key Calculations

### Age Logic
- **Suspended Quotations**: Age frozen when quotation suspended (`age.S`)
- **S-Period Rotation**: Automatic period assignment (S, S-1, S-2, etc.)
- **Weighted Analysis**: Stock volume × age for aging pressure metrics

### Reserve Classification
```python
Reserve Fini = NOT statut.startswith('N') AND codrs.startswith('OC')
Disponible = Everything else
```

### Procurement Metrics
- Days of Supply = Total Stock / Daily Forecast
- Stock to Forecast Ratio = Current Stock / 30-day Forecast
- Aging Pressure = Sum(Volume × Age Weight)

## Data Model

### Input Schema (Crystal Export)
| Field | Type | Description |
|-------|------|-------------|
| famille | str | Product family |
| grade | str | Material grade |
| poids | float | Weight (tons) |
| statut | str | Stock status (N*, D*, etc.) |
| codrs | str | Reserve code (OC*, etc.) |
| date_entree | date | Entry date |
| date_cotation | date | Last quotation date |
| quantite_prevue_30j | float | 30-day forecast |

### Output Schema (Dashboard)
All input fields plus:
| Field | Type | Description |
|-------|------|-------------|
| age_jours | int | Days in inventory |
| age_bracket | str | S, S-1, S-2, etc. |
| classification | str | Reserve Fini, Disponible |
| jours_vente | float | Days of supply |
| pression_age | float | Aging pressure score |

## Performance

- **Data refresh**: 2-3 seconds (100k+ records)
- **Dashboard load**: <1 second
- **Memory footprint**: 150-200 MB (500k records)

Dashboard renders 8+ interactive Plotly charts with drill-down capability.

## Examples

### Track Stock Evolution Over Time
```python
fig = px.line(
    data, 
    x='date', 
    y='stock_total', 
    color='famille',
    title='Monthly Stock Evolution by Family'
)
fig.show()
```

### Identify Overstocked Items
```python
overstocked = data[data['jours_vente'] > 120].sort_values('jours_vente', ascending=False)
print(overstocked[['famille', 'grade', 'poids', 'jours_vente']])
```

### Export Committee Report
```python
from pipeline.transforms import generate_committee_report
report = generate_committee_report(data, period='current')
report.to_excel('reports/stock_committee_report.xlsx')
```

## Common Issues

**Dashboard won't start**: Check port 8050 is available or modify in `app.py`
```python
app.run_server(port=8051)  # Use different port
```

**Missing data columns**: Verify Crystal export format matches `config/column_mapping.py`

**Age calculations incorrect**: Check date formats and quotation status in `pipeline/calculations.py`

## Roadmap

- [ ] Real-time ERP integration (webhook-based updates)
- [ ] Multi-site consolidation
- [ ] Predictive aging forecasts (ML-based)
- [ ] Mobile app for mobile users
- [ ] Integration with procurement systems

## Contributing

Internal contributions welcome. Follow PEP8 style guide.

## License

Internal use only.

## Contact

For questions or feature requests, open an issue or contact the maintainer.

---

**Built for industrial supply chain teams managing complex multi-family inventory with procurement constraints.**
