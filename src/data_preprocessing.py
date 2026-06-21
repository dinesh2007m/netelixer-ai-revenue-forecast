import pandas as pd

meta = pd.read_csv("meta_ads_campaign_stats.csv")
google = pd.read_csv("google_ads_campaign_stats.csv")
bing = pd.read_csv("bing_campaign_stats.csv")
meta_new = pd.DataFrame()

meta_new["date"] = meta["date_start"]
meta_new["channel"] = "Meta"
meta_new["campaign_name"] = meta["campaign_name"]
meta_new["spend"] = meta["spend"]
meta_new["clicks"] = meta["clicks"]
meta_new["impressions"] = meta["impressions"]
meta_new["conversions"] = meta["conversion"]
meta_new["budget"] = meta["daily_budget"]
meta_new["revenue"] = 0
print(meta_new.head())
google_new = pd.DataFrame()

google_new["date"] = google["segments_date"]
google_new["channel"] = "Google"
google_new["campaign_name"] = google["campaign_name"]

google_new["spend"] = google["metrics_cost_micros"] / 1000000

google_new["clicks"] = google["metrics_clicks"]

google_new["impressions"] = google["metrics_impressions"]

google_new["conversions"] = google["metrics_conversions"]

google_new["budget"] = google["campaign_budget_amount"]

google_new["revenue"] = google["metrics_conversions_value"]

print(google_new.head())
bing_new = pd.DataFrame()

bing_new["date"] = bing["TimePeriod"]

bing_new["channel"] = "Bing"

bing_new["campaign_name"] = bing["CampaignName"]

bing_new["spend"] = bing["Spend"]

bing_new["clicks"] = bing["Clicks"]

bing_new["impressions"] = bing["Impressions"]

bing_new["conversions"] = bing["Conversions"]

bing_new["budget"] = bing["DailyBudget"]

bing_new["revenue"] = bing["Revenue"]

print(bing_new.head())
master = pd.concat(
    [meta_new, google_new, bing_new],
    ignore_index=True
)
print("\nMASTER DATASET")

print(master.head())

print("\nSHAPE")
print(master.shape)

print("\nCOLUMNS")
print(master.columns)

print("\nMISSING VALUES")
print(master.isnull().sum())

master["budget"] = master["budget"].fillna(0)

print(master["channel"].value_counts())
print("\nREVENUE BY CHANNEL")
print(master.groupby("channel")["revenue"].sum())
master.to_csv("master_dataset.csv", index=False)

print("Saved Successfully")