import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

class DemandPredictor:
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=50, random_state=42)
        self.is_trained = False

    def train_mock_data(self):
        # Features: Zone_ID (0-4), Hour (0-23), DayOfWeek (0-6), Traffic_Index (1.0-5.0)
        np.random.seed(42)
        n_samples = 2000

        zone_ids = np.random.randint(0, 5, size=n_samples)
        hours = np.random.randint(0, 24, size=n_samples)
        day_of_week = np.random.randint(0, 7, size=n_samples)
        traffic = np.random.uniform(1.0, 5.0, size=n_samples)

        # Target: Resource demand units
        demand = (
            (zone_ids * 5)
            + (np.sin(hours / 24 * np.pi) * 30)
            + (traffic * 4)
            + np.random.normal(0, 3, size=n_samples)
        )
        demand = np.clip(demand, 5, 100)

        df = pd.DataFrame({
            "zone_id": zone_ids,
            "hour": hours,
            "day_of_week": day_of_week,
            "traffic_index": traffic,
            "demand": demand
        })

        X = df[["zone_id", "hour", "day_of_week", "traffic_index"]]
        y = df["demand"]

        self.model.fit(X, y)
        self.is_trained = True

    def predict(self, zone_id: int, hour: int, day_of_week: int, traffic_index: float) -> float:
        if not self.is_trained:
            self.train_mock_data()
        input_data = pd.DataFrame([{
            "zone_id": zone_id,
            "hour": hour,
            "day_of_week": day_of_week,
            "traffic_index": traffic_index
        }])
        return round(float(self.model.predict(input_data)[0]), 1)

predictor = DemandPredictor()
predictor.train_mock_data()