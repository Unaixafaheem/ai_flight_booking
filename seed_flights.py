from pymongo import MongoClient
from dotenv import load_dotenv
from datetime import datetime, timedelta
import certifi
import os
import random

load_dotenv()

try:
    mongo_uri = os.getenv("MONGO_URI")

    if not mongo_uri:
        raise ValueError("MONGO_URI not found. Check your .env file.")

    client = MongoClient(mongo_uri, tlsCAFile=certifi.where())
    db = client.flight_booking

    db.flights.delete_many({})
    print("Existing flights cleared.")

    airlines = ["SkyVoyage Air", "PIA", "AirSial", "SereneAir", "FlyJinnah"]
    local_cities = ["Karachi", "Lahore", "Islamabad", "Multan", "Peshawar"]
    international = ["Dubai", "London", "New York", "Istanbul", "Singapore"]

    flights_list = []

    for i in range(1, 31):
        is_intl = random.choice([True, False])
        from_c = random.choice(local_cities)

        if is_intl:
            to_c = random.choice(international)
        else:
            to_c = random.choice([c for c in local_cities if c != from_c])

        month = random.randint(1, 12)
        day = random.randint(1, 28)
        flight_date = datetime(2026, month, day)

        flights_list.append({
            "flight_id": f"SV-{100 + i}",
            "airline": random.choice(airlines),
            "from_city": from_c,
            "to_city": to_c,
            "base_price": random.randint(15000, 85000),
            "time": f"{random.randint(1, 12)}:{random.choice(['00', '30'])} {random.choice(['AM', 'PM'])}",
            "date": flight_date.strftime("%Y-%m-%d")
        })

    for i in range(31, 41):
        is_intl = random.choice([True, False])
        from_c = random.choice(local_cities)

        if is_intl:
            to_c = random.choice(international)
        else:
            to_c = random.choice([c for c in local_cities if c != from_c])

        flight_date = datetime.now() + timedelta(days=random.randint(1, 30))

        flights_list.append({
            "flight_id": f"SV-{100 + i}",
            "airline": random.choice(airlines),
            "from_city": from_c,
            "to_city": to_c,
            "base_price": random.randint(15000, 85000),
            "time": f"{random.randint(1, 12)}:{random.choice(['00', '30'])} {random.choice(['AM', 'PM'])}",
            "date": flight_date.strftime("%Y-%m-%d")
        })

    flights_list.append({
        "flight_id": "SV-2026",
        "airline": "SkyVoyage Air",
        "from_city": "Multan",
        "to_city": "London",
        "base_price": 85000,
        "time": "10:00 AM",
        "date": "2026-01-01"
    })

    db.flights.insert_many(flights_list)
    print(f"Successfully saved {len(flights_list)} flights to Atlas database: flight_booking.flights")

    print("\nSample Flight Entries:")
    for flight in flights_list[:5]:
        print(f"{flight['flight_id']} | {flight['from_city']} -> {flight['to_city']} | {flight['date']} | Rs. {flight['base_price']}")

except Exception as e:
    print(f"Error connecting to MongoDB: {e}")