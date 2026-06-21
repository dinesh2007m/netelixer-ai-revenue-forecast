import pandas as pd
import pickle

df = pd.read_csv("master_dataset.csv")

df["date"] = pd.to_datetime(df["date"])

df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day

# Features
X = df[[
    "spend",
    "clicks",
    "impressions",
    "conversions",
    "budget",
    "year",
    "month",
    "day"
]]

# Target
y = df["revenue"]

print(X.head())

print("\nTARGET")
print(y.head())
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Train Shape:", X_train.shape)
print("Test Shape:", X_test.shape)

from sklearn.ensemble import RandomForestRegressor

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

print("MODEL TRAINED SUCCESSFULLY")

predictions = model.predict(X_test)

print("\nFIRST 10 PREDICTIONS")
print(predictions[:10])

from sklearn.metrics import r2_score

score = r2_score(y_test, predictions)

print("\nR2 SCORE")
print(score)
df["roas"] = df["revenue"] / (df["spend"] + 1)

print(df[["revenue","spend","roas"]].head())


with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully")