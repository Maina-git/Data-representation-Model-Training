import pandas as pd
from sklearn.tree import DecisionTreeRegressor
house_data = pd.read_json("data/houses.json")

#describe data
print(house_data.describe())

features =[
    "rooms",
    "bathrooms",
    "size"
]
x = house_data[features]
y = house_data["price"]

#train the model
model = DecisionTreeRegressor()
model.fit(x, y)

#make preditions 
predictions = model.predict([[5, 5, 250]])
print(predictions)





































