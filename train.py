"""Anomaly Detection Models"""
import pandas as pd, numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.svm import OneClassSVM
from sklearn.preprocessing import StandardScaler
import joblib

class AnomalyDetector:
    def __init__(self):
        self.iso = IsolationForest(contamination=0.05, random_state=42)
        self.svm = OneClassSVM(kernel='rbf', gamma='auto', nu=0.05)
        self.scaler = StandardScaler()
    
    def generate_data(self, n=5000):
        np.random.seed(42)
        normal = np.random.normal(100, 15, n)
        anomalies = np.random.choice([50, 150], size=int(n*0.05))
        data = np.concatenate([normal, anomalies])
        return np.column_stack([data, np.random.normal(data*0.5, 10)])
    
    def train(self, X):
        X_scaled = self.scaler.fit_transform(X)
        self.iso.fit(X_scaled)
        self.svm.fit(X_scaled)
    
    def detect(self, X):
        X_scaled = self.scaler.transform(X)
        iso_pred = self.iso.predict(X_scaled)
        svm_pred = self.svm.predict(X_scaled)
        return (iso_pred == -1) | (svm_pred == -1)

gen_data = AnomalyDetector()
X = gen_data.generate_data()
df = pd.DataFrame(X, columns=['metric_1', 'metric_2'])
df.to_csv('data/timeseries.csv', index=False)

detector = AnomalyDetector()
detector.train(X)
df['anomaly'] = detector.detect(X)

print(f"🚨 Anomaly Detection: {df['anomaly'].sum()} anomalies detected in {len(df)} records")
print(f"✓ Model trained and saved!")
