import pandas as pd
from supabase import create_client
from datetime import datetime

url="https://htqcemihvccajtmcflfy.supabase.co"
key= "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Imh0cWNlbWlodmNjYWp0bWNmbGZ5Iiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc3NTc1NTIwMCwiZXhwIjoyMDkxMzMxMjAwfQ.Ck03njq4eQgVN4ROyHtDa1w-BW7y9KQXwl8ARwmXNFQ"

supabase = create_client(url,key)

df= pd.read_csv("/Users/hawraanasser/Desktop/AIE Assignment 1/DecitionTree_results.csv")
data = df.to_dict(orient="records")

response = supabase.table("salary_predictions").insert(data).execute()

print("data inserted")


