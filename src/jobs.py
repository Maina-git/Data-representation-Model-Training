import pandas as pd
jobs_data = pd.read_csv("data/job_applications.csv")

print("Shows representaion")
print(jobs_data)


summary = jobs_data.describe()

print("Shows summary")
print(summary)

#head
print("Shows head")
print(summary.head())
print("Shows tail")
print(summary.tail())
print("Shape")
print(jobs_data.shape)


