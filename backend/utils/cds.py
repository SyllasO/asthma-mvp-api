def asthma_recommendation(risk: str) -> str:
    if risk == "Low":
        return "Normal outdoor activity is safe."
    elif risk == "Moderate":
        return "Sensitive individuals should limit prolonged outdoor exertion."
    elif risk == "High":
        return "Avoid outdoor activity. Consider wearing an N95 mask."
    elif risk == "Very High":
        return "Stay indoors and use air filtration if available."
    else:
        return "Hazardous air quality. Seek medical guidance if symptoms worsen."

