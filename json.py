import json

new_city = input("Enter a city: ")
new_population = int(input("Enter a population: "))

try:
    with open("cities.json", "r") as f:
        cities = json.load(f)
        print(cities)
except FileNotFoundError:
        cities = {}

cities[new_city] = new_population

with open("cities.json", "w") as f:
    json.dump(cities, f, indent=4)

print(f"Added {new_city} (pop: {new_population}) to cities.json")
print("Updated cities:", cities)
