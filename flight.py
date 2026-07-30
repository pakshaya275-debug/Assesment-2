# flight.py

flights = [
    {"flight": "F101", "departure": "10:00", "delay": 45},
    {"flight": "F102", "departure": "09:30", "delay": 120},
    {"flight": "F103", "departure": "11:15", "delay": 30}
]

# Flights delayed more than 60 minutes
delayed = [f for f in flights if f["delay"] > 60]

# Longest delay
longest = max(flights, key=lambda x: x["delay"])

# Average delay
avg_delay = sum(f["delay"] for f in flights) / len(flights)

# Sort by departure time
sorted_flights = sorted(flights, key=lambda x: x["departure"])

print("Flights Delayed More Than 60 Minutes:")
for f in delayed:
    print(f["flight"])

print("\nFlight with Longest Delay:", longest["flight"])

print("\nAverage Delay:", avg_delay)

print("\nFlights Sorted by Departure Time:")
for f in sorted_flights:
    print(f["flight"], f["departure"], "Delay:", f["delay"])
