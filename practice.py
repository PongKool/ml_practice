from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pandas as pd

print("1. Loading the Breast Cancer dataset...")
data = load_breast_cancer()
X = pd.DataFrame(data.data, columns=data.feature_names) # The tumor measurements
y = data.target # The answers (0 = malignant, 1 = benign)

print("2. Splitting data into Training and Testing sets...")
# We use 80% of the data to train the model, and hide 20% to test it later
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("3. Initializing the Random Forest Model...")
# n_estimators=100 means we are building 100 decision trees
model = RandomForestClassifier(n_estimators=100, random_state=42)

print("4. Training the model (This is where the magic happens!)...")
model.fit(X_train, y_train)

print("5. Making predictions on the hidden test data...")
predictions = model.predict(X_test)

# Evaluate how smart the model is
accuracy = accuracy_score(y_test, predictions)
print(f"\n🎉 Model Accuracy: {accuracy * 100:.2f}%")
