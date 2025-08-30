# EconoMind AI Platform

EconoMind is a Flask-based backend application designed to provide economic data analysis, AI predictions, budget tracking, and investment simulations. This platform aims to assist users in making informed financial decisions based on real-time data and predictive analytics.

## Project Structure

```
economind-backend
├── app
│   ├── __init__.py
│   ├── routes
│   │   ├── economic_data.py
│   │   ├── ai_predictions.py
│   │   ├── budget_tracking.py
│   │   └── investment_simulations.py
│   ├── models
│   │   ├── economic_data.py
│   │   ├── ai_prediction.py
│   │   ├── budget.py
│   │   └── investment.py
│   └── utils
│       └── data_generator.py
├── requirements.txt
├── config.py
├── run.py
└── .gitignore
```

## Features

- **Economic Data**: Access and generate economic indicators such as GDP, inflation rates, unemployment rates, and stock indices.
- **AI Predictions**: Generate and retrieve AI-driven predictions based on economic data, including confidence levels and potential impacts.
- **Budget Tracking**: Monitor budget categories, allocated amounts, spent amounts, and efficiency scores to help manage finances effectively.
- **Investment Simulations**: Simulate various investment scenarios, analyze portfolio distributions, and assess potential returns and risks.

## Setup Instructions

1. **Clone the Repository**:
   ```
   git clone <repository-url>
   cd economind-backend
   ```

2. **Install Dependencies**:
   Ensure you have Python and pip installed, then run:
   ```
   pip install -r requirements.txt
   ```

3. **Configuration**:
   Update the `config.py` file with your environment-specific settings.

4. **Run the Application**:
   Start the Flask application by executing:
   ```
   python run.py
   ```

## API Endpoints

- **Economic Data**:
  - `GET /economic-data`: Retrieve all economic data.
  - `GET /economic-data/latest`: Retrieve the latest economic data.
  - `POST /economic-data/generate`: Generate new economic data points.

- **AI Predictions**:
  - `GET /ai-predictions`: Retrieve all AI predictions.
  - `POST /ai-predictions/analyze`: Run analysis to generate new predictions.

- **Budget Tracking**:
  - `GET /budget`: Retrieve budget data.
  - `GET /budget/efficiency`: Retrieve efficiency scores.

- **Investment Simulations**:
  - `GET /investments`: Retrieve investment scenarios.
  - `GET /investments/portfolio`: Retrieve portfolio distribution data.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
