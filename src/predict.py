import pandas as pd

def predict_new(model, data_dict):
    df = pd.DataFrame([data_dict])
    prediction = model.predict(df)[0]
    return prediction