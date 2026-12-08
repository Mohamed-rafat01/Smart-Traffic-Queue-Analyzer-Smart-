# Smart Traffic Queue Analyzer

A calculus-based educational simulation that demonstrates how derivatives can describe changes in a modeled traffic queue over time.

## Mathematical model

The project uses the quadratic function:

```text
y = -1.5x^2 + 12x + 8
```

where:
- `x` is time in minutes, from 0 to 6.
- `y` is the modeled number of waiting vehicles.

Its first derivative is:

```text
y' = -3x + 12
```

The derivative represents the rate of change of the modeled queue. Setting it to zero gives `x = 4`. Substituting into the original function gives a maximum modeled value of `32` vehicles.

## Features

- Interactive time slider.
- Estimated queue size and derivative/rate.
- Increasing, near-peak, and decreasing status.
- User-defined queue alert threshold.
- Queue curve with selected-time and maximum markers.
- Simulation data table and CSV export.
- In-app calculus explanation.

## Technology

- Python
- Streamlit
- NumPy
- Pandas
- Matplotlib
- Pytest

## Project structure

```text
SmartTrafficAnalyzer/
├── app.py
├── calculations.py
├── data_manager.py
├── visualization.py
├── requirements.txt
├── README.md
├── docs/
│   ├── CODE_GUIDE_AR.md
│   └── TEAM_DIVISION_AR.md
└── tests/
    └── test_calculations.py
```

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in the project folder.
3. (Recommended) Create and activate a virtual environment.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Start the app:

```bash
streamlit run app.py
```

6. Run tests:

```bash
pytest -q
```

## Important limitations

This is a classroom mathematical simulation using a predefined quadratic equation. It does not collect live traffic-camera or sensor data, model all real-world traffic factors, or control traffic signals. Real deployment would require validated traffic data, domain review, and a substantially more complete model.

## Team documentation

Arabic code explanation and team task division are available in the `docs/` directory.
