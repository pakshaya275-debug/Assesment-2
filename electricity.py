# electricity.py

houses = [
    {"house": "H101", "units": 250, "solar": 50},
    {"house": "H102", "units": 120, "solar": 150},
    {"house": "H103", "units": 350, "solar": 100}
]

# Calculate net and bill
for h in houses:
    h["net"] = max(0, h["units"] - h["solar"])
    h["bill"] = h["net"] * 5

# Green incentive (solar > units)
green = [h["house"] for h in houses if h["solar"] > h["units"]]

# Highest consumer
highest = max(houses, key=lambda x: x["units"])

print("Green Incentive Houses:")
for g in green:
    print(g)

print("\nHighest Consumer:", highest["house"])

print("\nSummary Report:")
for h in houses:
    print(h["house"], "Net:", h["net"], "Bill:", h["bill"])
