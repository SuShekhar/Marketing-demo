# Agentic Campaign Optimization Engine

A Streamlit workshop app demonstrating how AI agents can analyze marketing data, identify underperforming segments, rewrite ad creative, and recommend budget reallocations.

## Project Structure
- `app.py` - main Streamlit app shell and page navigation.
- `data.py` - dummy marketing data generation, derived metrics, and Excel export.
- `marketing_data.xlsx` - generated dataset exported when first running `app.py`.
- `requirements.txt` - dependencies for running the app.

## Setup
1. Create a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
streamlit run app.py
```

## Features
- Campaign Dashboard with interactive Plotly charts.
- Anomaly Detection highlighting CPA and CTR underperformers.
- Agent Creative Optimization simulation with a fictional AI response.
- Budget Reallocation Engine recommending a 20% shift away from weak segments.

## Notes
The app generates a dummy dataset with 500+ rows and intentionally low-performing segments for demonstration.
