import pandas as pd
from ollama import chat  # use chat instead of Ollama class

# Load test data with predictions
df = pd.read_csv("/Users/hawraanasser/Desktop/AIE Assignment 1/DecitionTree_results.csv")
df = df.head(20)

# Convert to JSON
input_json = df.to_dict(orient="records")

# Prompt for storytelling style with visualization
prompt = f"""
You are a professional data analyst.
You have the following dataset of employee job details and predicted salaries:

{input_json}

Please generate a storytelling report including:
1. Narrative summarizing the salary landscape.
2. Insights on experience, job role, company size, and remote ratio.
3. Insights from a single example of why the corresponding employee should get the predicted salary.
4. Make it readable for a business client.
"""

# Call the LLM
response = chat(model="phi", messages=[{"role": "user", "content": prompt}])

# Save LLM report to file
with open("/Users/hawraanasser/Desktop/AIE Assignment 1/LLM_results.txt", "w") as f:
    f.write(response["message"]["content"])

print("LLM report saved to salary_report.txt")