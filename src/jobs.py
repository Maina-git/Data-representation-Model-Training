import pandas as pd
jobs_data = pd.read_csv("data/job_applications.csv")

print("Shows representaion")
print(jobs_data)

#head
#print("Shows head")
#print(summary.head())
#print("Shows tail")
#print(summary.tail())
#print("Shape")
#print(jobs_data.shape)

freedata = jobs_data.dropna(axis=0)

print(freedata)
y = jobs_data.experience_years

print(y)







