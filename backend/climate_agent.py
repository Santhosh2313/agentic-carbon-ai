import numpy as np
from sklearn.linear_model import LinearRegression

class ClimateIntelligenceAgent:
    def __init__(self):
        # Historical data (example global avg temp)
        self.years = np.array([2000, 2005, 2010, 2015, 2020]).reshape(-1, 1)
        self.temps = np.array([14.1, 14.3, 14.6, 14.9, 15.2])
        self.model = LinearRegression()
        self.model.fit(self.years, self.temps)

    def analyze_climate_risk(self, target_year=2027):
        predicted_temp = self.model.predict([[target_year]])[0]

        # Risk reasoning (agent decision logic)
        if predicted_temp >= 15.8:
            risk = "HIGH"
            message = (
                "Based on rising temperature trends, your region may experience "
                "more frequent and severe heatwaves by {}."
            ).format(target_year)
            recommendation = (
                "I recommend improving home energy efficiency, using reflective roofs, "
                "and reducing electricity consumption during peak hours."
            )

        elif predicted_temp >= 15.4:
            risk = "MODERATE"
            message = (
                "Temperature trends indicate a moderate increase in heat stress risk by {}."
            ).format(target_year)
            recommendation = (
                "Consider energy-efficient appliances and planting trees around your home."
            )

        else:
            risk = "LOW"
            message = (
                "Current climate trends show relatively stable temperature changes up to {}."
            ).format(target_year)
            recommendation = (
                "Continue sustainable practices to maintain low climate risk."
            )

        return {
            "predicted_temperature": round(predicted_temp, 2),
            "risk_level": risk,
            "explanation": message,
            "recommendation": recommendation
        }
