import pandas as pd
import numpy as np
import random

countries = [
    "Pakistan","India","China","USA","Germany","Brazil","UK","Nigeria",
    "France","Japan","Canada","Australia","Italy","Spain","Russia",
    "South Africa","Indonesia","Turkey","Mexico","Saudi Arabia"
]

regions = {
    "Pakistan":"Asia","India":"Asia","China":"Asia","USA":"North America",
    "Germany":"Europe","Brazil":"South America","UK":"Europe","Nigeria":"Africa",
    "France":"Europe","Japan":"Asia","Canada":"North America","Australia":"Oceania",
    "Italy":"Europe","Spain":"Europe","Russia":"Europe",
    "South Africa":"Africa","Indonesia":"Asia","Turkey":"Asia",
    "Mexico":"North America","Saudi Arabia":"Asia"
}

data = []

for year in range(2000, 2024):
    for country in countries:
        data.append({
            "country": country,
            "region": regions[country],
            "year": year,
            "gdp": random.randint(50, 23000) * 1e9,
            "population": random.randint(5, 1400) * 1e6,
            "life_expectancy": round(random.uniform(50, 85), 1),
            "inflation": round(random.uniform(1, 15), 2),
            "unemployment": round(random.uniform(2, 25), 2),
            "literacy_rate": round(random.uniform(50, 100), 1)
        })

df = pd.DataFrame(data)
df.to_csv("data/big_world_data.csv", index=False)

print("✅ Dataset created!")