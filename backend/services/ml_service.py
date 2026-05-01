import numpy as np
import pickle
import os

def load_model():
    model_path = os.path.join(os.path.dirname(__file__), '../model/crop_model.pkl')
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    return model

model = load_model()

FEATURES = ['nitrogen', 'phosphorus', 'potassium', 'temperature', 'humidity', 'ph', 'rainfall']

# Example label mapping (customize as per your model)
LABELS = [
    'rice', 'wheat', 'maize', 'cotton', 'sugarcane', 'barley', 'millet', 'oilseeds', 'pulses', 'fruits', 'vegetables'
]

def recommend_crop(data):
    try:
        X = np.array([[float(data[feature]) for feature in FEATURES]])
        pred = model.predict(X)[0]
        if isinstance(pred, (int, np.integer)):
            return LABELS[pred] if pred < len(LABELS) else str(pred)
        return str(pred)
    except Exception as e:
        raise Exception(f"ML prediction error: {e}")
