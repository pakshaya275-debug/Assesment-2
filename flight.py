flights = []

n = int(input("Enter number of flights: "))

for i in range(n):
    print(f"\nEnter details for flight {i+1}")
    flight_no = input("Flight Number: ")
    destination = input("Destination: ")
    time = input("Departure Time (HH:MM): ")
    delay = int(input("Delay (in mins): "))

    flights.append({
        "flight_no": flight_no,
        "destination": destination,
        "time": time,
        "delay": delay
    })

# Display delayed flights
print("\nDelayed Flights:")
for f in flights:
    if f["delay"] > 0:
        print(f)

# Longest delay
max_delay = max(f["delay"] for f in flights)
print("\nLongest Delay:", max_delay)

# Average delay
avg_delay = sum(f["delay"] for f in flights) / len(flights)
print("Average Delay:", avg_delay)

# Sort by time
sorted_flights = sorted(flights, key=lambda x: x["time"])
print("\nFlights Sorted by Time:")
for f in sorted_flights:
    print(f)

# Delay > 60 mins
print("\nFlights delayed more than 60 minutes:")
for f in flights:
    if f["delay"] > 60:
        print(f)

        
