import json

# Load JSON from file (Pointed to student.csv containing the JSON data)
with open("student.csv", "r") as file:
    parsed = json.load(file)

print(parsed["name"]) # Output: Ayo