# Analyse du trafic aérien - projet personnel

import pandas as pd

# Chargement des données
df = pd.read_csv("../data/air_traffic_europe_clean.csv")

# Création de la colonne année
df["year"] = df["TIME_PERIOD"].str[:4]

# Trafic total par année
traffic_by_year = df.groupby("year")["OBS_VALUE"].sum()

print(traffic_by_year)
