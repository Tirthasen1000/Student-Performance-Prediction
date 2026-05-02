import pandas as pd
import numpy as np

def generate_data(n=500):
    np.random.seed(42)

    data = pd.DataFrame({
        "study_hours": np.random.uniform(1, 10, n),
        "attendance": np.random.uniform(50, 100, n),
        "sleep_hours": np.random.uniform(4, 9, n),
        "previous_marks": np.random.uniform(40, 100, n)
    })

    data["final_score"] = (
        data["study_hours"] * 5 +
        data["attendance"] * 0.3 +
        data["sleep_hours"] * 2 +
        data["previous_marks"] * 0.5 +
        np.random.normal(0, 5, n)
    )

    return data