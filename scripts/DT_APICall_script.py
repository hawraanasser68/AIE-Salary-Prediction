import pandas as pd
import requests

# API URL
API_URL = "http://127.0.0.1:8000/predict"

# Load your test data
df = pd.read_csv("/Users/hawraanasser/Desktop/AIE Assignment 1/data/X_test.csv")

results = []

for _, row in df.iterrows():
    input_data = row.to_dict()

    response = requests.post(API_URL, json=input_data)

    print("\nInput:", input_data)
    print("Status code:", response.status_code)
    print("Response:", response.text)

    try:
        prediction = response.json()["predicted_salary"]
    except:
        prediction = None

    input_data["predicted_salary"] = prediction
    results.append(input_data)

# Convert results to DataFrame
df_results = pd.DataFrame(results)
df_results.to_csv("DecitionTree_results.csv", index=False)
