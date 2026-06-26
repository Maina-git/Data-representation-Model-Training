import pandas  as pd
hostels_booking_data = pd.read_csv("data/hostels_booking.csv")


hostels_booking_data.dropna(axis=0)

print(hostels_booking_data)

y = hostels_booking_data.total_amount

print(y)












