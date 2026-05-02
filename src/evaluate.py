from sklearn.metrics import r2_score, mean_absolute_error

def evaluate_model(y_test, preds):
    r2 = r2_score(y_test, preds)
    mae = mean_absolute_error(y_test, preds)

    return r2, mae