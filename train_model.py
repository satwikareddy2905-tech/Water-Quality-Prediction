import pandas as pd
import joblib
from sklearn.multioutput import MultiOutputRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# Load the dataset
df = pd.read_csv("PB_All_2000_2021_named.csv", sep=";")

# Rename Station_ID to id and Year to year to match existing prediction and training columns
df = df.rename(columns={"Station_ID": "id", "Year": "year"})

pollutants = ['O2', 'NO3', 'NO2', 'SO4', 'PO4', 'CL']

# Clean any missing values just in case
df = df.dropna(subset=pollutants + ['id', 'year'])

# Features and target
X = df[['id', 'year']]
y = df[pollutants]

# One-hot encode id
X_encoded = pd.get_dummies(X, columns=['id'], drop_first=True)

# Train, test split
X_train, X_test, y_train, y_test = train_test_split(
    X_encoded, y, test_size=0.2, random_state=42
)

# Train Random Forest regressor
print("Training the MultiOutput RandomForestRegressor model...")
model = MultiOutputRegressor(RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1))
model.fit(X_train, y_train)

# Evaluate on test set
y_pred = model.predict(X_test)
print("\nModel Performance on the Test Data:")
for i, pollutant in enumerate(pollutants):
    mse = mean_squared_error(y_test.iloc[:, i], y_pred[:, i])
    r2 = r2_score(y_test.iloc[:, i], y_pred[:, i])
    print(f"{pollutant}:")
    print(f"   MSE: {mse:.4f}")
    print(f"   R2: {r2:.4f}")
    print()

# Save pickles
joblib.dump(model, 'pollution_model.pkl')
joblib.dump(X_encoded.columns.tolist(), 'model_columns.pkl')
print("Model and columns saved successfully to pollution_model.pkl and model_columns.pkl")
