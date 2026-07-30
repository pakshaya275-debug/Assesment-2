flights = [
    {"flight": "F101", "seats": 180, "booked": 150},
    {"flight": "F102", "seats": 200, "booked": 200},
    {"flight": "F103", "seats": 150, "booked": 120}
]

# Calculate available seats
for f in flights:
    f["available"] = f["seats"] - f["booked"]

# Fully booked flights
full = [f["flight"] for f in flights if f["booked"] == f["seats"]]

# Flight with maximum bookings
highest = max(flights, key=lambda x: x["booked"])

print("Fully Booked Flights:")
for f in full:
    print(f)

print("\nHighest Booking Flight:", highest["flight"])

print("\nFlight Summary:")
for f in flights:
    print(f["flight"], "Available Seats:", f["available"])
