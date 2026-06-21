import pandas as pd

meta = pd.read_csv("meta_ads_campaign_stats.csv")
google = pd.read_csv("google_ads_campaign_stats.csv")
bing = pd.read_csv("bing_campaign_stats.csv")

print("\nMETA COLUMNS:")
for col in meta.columns:
    print(col)

print("\nGOOGLE COLUMNS:")
for col in google.columns:
    print(col)

print("\nBING COLUMNS:")
for col in bing.columns:
    print(col)