import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

# Example: create a dummy dataset
data = pd.DataFrame({
    "pm25": [35, 80, 120, 160, 220],
    "pm10": [40, 90, 130, 170, 250],
    "o3": [10, 25, 40, 50, 80],
    "no2": [15, 40, 60, 80, 100],
    "temperature": [18, 20, 22, 25, 30],
    "humidity": [55, 60, 65, 70, 75],
    "wind_speed": [3.2, 4.5, 2.8, 5.0, 6.0],
    "risk_category": ["Low", "Moderate", "High", "Very High", "Hazardous"]
})

X = data[["pm25","pm10","o3","no2","temperature","humidity","wind_speed"]]
y = data["risk_category"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save the trained model
joblib.dump(model, "backend/models/asthma_rf_model.pkl")
print("✅ Model trained and saved!")

