houses = []

n = int(input("Enter number of houses: "))

for i in range(n):
    print(f"\nEnter details for house {i+1}")
    house_no = input("House Number: ")
    units = int(input("Units Consumed: "))
    solar = int(input("Solar Generation: "))

    houses.append({
        "house_no": house_no,
        "units": units,
        "solar": solar
    })

# Net usage
for h in houses:
    h["net"] = max(0, h["units"] - h["solar"])

# Bill calculation
def calculate_bill(units):
    if units <= 100:
        return units * 5
    elif units <= 300:
        return (100 * 5) + ((units - 100) * 7)
    else:
        return (100 * 5) + (200 * 7) + ((units - 300) * 10)

for h in houses:
    h["bill"] = calculate_bill(h["net"])

# Green incentive
print("\nGreen Incentive Houses:")
for h in houses:
    if h["solar"] >= h["units"]:
        print(h["house_no"])

# Highest consumer
highest = max(houses, key=lambda x: x["net"])
print("\nHighest Consumer:", highest["house_no"])

# Summary
print("\nSummary Report:")
for h in houses:
    print(h["house_no"], "Net:", h["net"], "Bill:", h["bill"])
