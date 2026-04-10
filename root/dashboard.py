import streamlit as st
import pandas as pd
from supabase import create_client
import matplotlib.pyplot as plt
import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()


# --- Page config ---
st.set_page_config(page_title="Salary Dashboard", layout="wide")


# --- Supabase connection ---
url = os.getenv("url")
key = os.getenv("key")
import streamlit as st
import pandas as pd
from supabase import create_client



supabase = create_client(url, key)

# --- Title ---
st.title("💼 Salary Prediction Dashboard")

# --- Load data ---
response = supabase.table("salary_predictions").select("*").execute()
df = pd.DataFrame(response.data)

if df.empty:
    st.warning("No data available")
    st.stop()

# -------------------------------
#  KPIs (TOP SECTION)
# -------------------------------
col1, col2, col3 = st.columns(3)

col1.metric("Average Salary", f"${int(df['predicted_salary'].mean())}")
col2.metric("Max Salary", f"${int(df['predicted_salary'].max())}")
col3.metric("Total Records", len(df))

# -------------------------------
# FILTERS
# -------------------------------
st.sidebar.header("Filters")

exp = st.sidebar.multiselect(
    "Experience Level",
    options=df["experience_level"].unique(),
    default=df["experience_level"].unique()
)

company = st.sidebar.multiselect(
    "Job Title",
    options=df["job_title"].unique(),
    default=df["job_title"].unique()
)

df_filtered = df[
    (df["experience_level"].isin(exp)) &
    (df["job_title"].isin(company))
]

# -------------------------------
# CHARTS
# -------------------------------

col1, col2 = st.columns(2)

# Chart 1: Salary by Experience
with col1:
    st.subheader("Salary by Experience Level")
    chart1 = df_filtered.groupby("experience_level")["predicted_salary"].mean()
    st.bar_chart(chart1)

# Chart 2: Salary by Company Size
with col2:
    st.subheader("Salary by Job Title")
    chart2 = df_filtered.groupby("job_title")["predicted_salary"].mean()
    st.bar_chart(chart2)

# -------------------------------
# DATA TABLE
# -------------------------------
st.subheader("Filtered Data")
st.dataframe(df_filtered)


# Count job titles
job_counts = df["job_title"].value_counts()

# Convert to percentages
job_percent = (job_counts / job_counts.sum()) * 100

# Keep only jobs >= 6%
main_jobs = job_percent[job_percent >= 6]

# Group everything else into "Others"
others = job_percent[job_percent < 6].sum()

# Combine back into one series
final_data = main_jobs.copy()
final_data["Others"] = others

# Plot pie chart
fig, ax = plt.subplots()

ax.pie(
    final_data,
    labels=final_data.index,
    autopct="%1.1f%%",
    startangle=90
)

ax.set_title("Job Title Distribution (%)")

st.pyplot(fig)


st.subheader("🧠 Predict Salary (New Employee)")

with st.form("prediction_form"):
    experience_level = st.selectbox("Experience Level", df["experience_level"].unique())
    employment_type = st.selectbox("Employment Type", df["employment_type"].unique())
    job_title = st.selectbox("Job Title", df["job_title"].unique())
    company_size = st.selectbox("Company Size", df["company_size"].unique())
    employee_residence = st.selectbox("Employee Residence", df["employee_residence"].unique())
    company_location = st.selectbox("Company Location", df["company_location"].unique())
    remote_ratio = st.number_input("Remote Ratio", min_value=0, max_value=100, step=10)
    work_year = st.number_input("Work Year", min_value=2020, max_value=2030, step=1)

    submit = st.form_submit_button("Predict Salary")

   

if submit:
    input_data = {
        "work_year": work_year,
        "experience_level": experience_level,
        "employment_type": employment_type,
        "job_title": job_title,
        "employee_residence": employee_residence,
        "remote_ratio": remote_ratio,
        "company_location": company_location,
        "company_size": company_size
    }

    import requests

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=input_data
    )

    st.write(response.status_code)
    st.write(response.json())

    prediction = response.json()["predicted_salary"]

    st.success(f"💰 Predicted Salary: ${prediction:.2f}")

    new_row = input_data.copy()
    new_row["predicted_salary"] = prediction

    supabase.table("salary_predictions").insert(new_row).execute()