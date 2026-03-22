import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle

print("Model training started")

df = pd.read_csv("sales.csv")

# Convert categorical data to numbers
df['Product'] = df['Product'].astype('category').cat.codes
df['Region'] = df['Region'].astype('category').cat.codes

X = df[['Product', 'Region', 'Quantity', 'Price']]
y = df['Sales']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

print("Model trained")

# Save model
pickle.dump(model, open("model.pkl", "wb"))

print("Model saved as model.pkl")