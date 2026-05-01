# Example: Train and export a simple crop recommendation model
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

# Example data (replace with your real dataset)
data = pd.DataFrame({
    'nitrogen': [90, 80, 60, 70, 100, 110],
    'phosphorus': [40, 35, 30, 25, 50, 55],
    'potassium': [40, 60, 50, 45, 60, 65],
    'temperature': [22, 24, 20, 23, 25, 21],
    'humidity': [80, 70, 75, 78, 85, 90],
    'ph': [6.5, 6.8, 6.2, 6.4, 6.7, 6.9],
    'rainfall': [200, 180, 220, 210, 230, 240],
    'label': [0, 1, 2, 0, 1, 2]  # 0: rice, 1: wheat, 2: maize
})

X = data[['nitrogen', 'phosphorus', 'potassium', 'temperature', 'humidity', 'ph', 'rainfall']]
y = data['label']

model = RandomForestClassifier()
model.fit(X, y)

# Export model
os.makedirs('model', exist_ok=True)
with open('model/crop_model.pkl', 'wb') as f:
    pickle.dump(model, f)

print('Model trained and saved to model/crop_model.pkl')
