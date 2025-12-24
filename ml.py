
import numpy as np
from sklearn.ensemble import IsolationForest
model = IsolationForest(contamination=0.05, random_state=42)
def train():
    data = np.random.normal(size=(1000,1))
    model.fit(data)
def score(amount):
    return model.decision_function([[amount]])[0]
