import pandas  as pd
hostels_booking_data = pd.read_csv("data/hostels_booking.csv")

summary=hostels_booking_data.describe()
#represent  the data absolutly
print(hostels_booking_data)

#give summary of  data absolutely
print(summary)









