import random
import string
import pandas as pd

# Function to generate random participant names
def random_name():
    first_names = ['Aarav', 'Ishita', 'Vihaan', 'Ananya', 'Karan', 'Neha', 'Arjun', 'Riya', 'Dev', 'Priya']
    last_names = ['Sharma', 'Patel', 'Gupta', 'Singh', 'Reddy', 'Verma', 'Yadav', 'Nair', 'Kumar', 'Bose']
    return f"{random.choice(first_names)} {random.choice(last_names)}"

# Function to generate marathon data
def generate_marathon_records(num_participants=20):
    records = []
    
    for i in range(1, num_participants + 1):
        name = random_name()
        age = random.randint(18, 60)
        bib_number = ''.join(random.choices(string.digits, k=4))
        distance_km = random.choice([5, 10, 21, 42])  # Marathon categories
        time_minutes = round(random.uniform(20, 300), 2)  # random completion time
        speed = round(distance_km / (time_minutes / 60), 2)  # km/hr
        
        record = {
            'Rank': i,
            'Bib Number': bib_number,
            'Name': name,
            'Age': age,
            'Distance (km)': distance_km,
            'Time (min)': time_minutes,
            'Speed (km/hr)': speed
        }
        records.append(record)
    
    # Sort by completion time (ascending = faster)
    records = sorted(records, key=lambda x: x['Time (min)'])
    
    # Assign rank after sorting
    for idx, rec in enumerate(records, start=1):
        rec['Rank'] = idx
    
    return
