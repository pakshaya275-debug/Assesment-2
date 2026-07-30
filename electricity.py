houses = [
    {"house": "H101", "units": 250, "solar": 50},
    {"house": "H102", "units": 120, "solar": 150},
    {"house": "H103", "units": 350, "solar": 100}
]

for h in houses:
    h["net"] = h["units"] - h["solar"]
    h["bill"] = h["net"] * 5 if h["net"] > 0 else h["net"] * 5

green = [h["house"] for h in houses if h["solar"] > h["units"]]
highest = max(houses, key=lambda x: x["units"])

print("Green Incentive Houses:")
for g in green:
    print(g)

print("\nHighest Consumer:", highest["house"])

print("\nSummary Report:")
for h in houses:
    print(h["house"], "Net:", h["net"], "Bill:", h["bill"])
