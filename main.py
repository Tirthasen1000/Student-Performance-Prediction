import joblib
import pandas as pd
from src.data_generator import generate_data
from src.preprocessing import split_data
from src.model import train_models
from src.evaluate import evaluate_model

# Generate data
df = generate_data()
df.to_csv("data/students.csv", index=False)

# Split
X_train, X_test, y_train, y_test = split_data(df)

# Train models
lr, rf = train_models(X_train, y_train)

# Predict
lr_preds = lr.predict(X_test)
rf_preds = rf.predict(X_test)

# Evaluate
lr_r2, lr_mae = evaluate_model(y_test, lr_preds)
rf_r2, rf_mae = evaluate_model(y_test, rf_preds)

print("Linear Regression R2:", lr_r2)
print("Random Forest R2:", rf_r2)

# Save models
joblib.dump(lr, "models/linear_model.pkl")
joblib.dump(rf, "models/rf_model.pkl")

# Save predictions
output = X_test.copy()
output["actual"] = y_test
output["rf_predicted"] = rf_preds
output.to_csv("outputs/predictions.csv", index=False)

# Save metrics
with open("outputs/metrics.txt", "w") as f:
    f.write(f"LR R2: {lr_r2}\nRF R2: {rf_r2}\n")