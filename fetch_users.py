import requests
import csv

API_URL = "https://jsonplaceholder.typicode.com/users"
OUTPUT_FILE = "users.csv"

def fetch_users():
    response = requests.get(API_URL)
    users = response.json()

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["ID","Name","Username","Email"])

        for user in users:
            writer.writerow([
                user["id"],
                user["name"],
                user["username"],
                user["email"]
            ])

    print("Data saved to users.csv")

fetch_users()
