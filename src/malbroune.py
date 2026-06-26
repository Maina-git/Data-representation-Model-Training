import pandas as pd
malbroune_data = pd.read_csv("data/malbroune.csv")

malbroune_data.dropna(axis=0)

print(malbroune_data.describe())

#model starts here 
y = malbroune_data.Price
#features
malbroune_features = [
    "Rooms",
    "Distance",
    "Postcode",
    "Bedroom2",
    "Bathroom",
    "Car",
    "Landsize",
    "BuildingArea",
    "YearBuilt",
    "Lattitude",
    "Longtitude",
    "Propertycount"
]

x = malbroune_data[malbroune_features]

print(x.describe())
print(x.head())