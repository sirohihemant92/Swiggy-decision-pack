import sys
sys.path.insert(0, ".")
from pathlib import Path
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]

def city_name(x):
    key = x.strip().lower()
    return {"bangalore":"Bengaluru", "new delhi":"Delhi", "bombay":"Mumbai", "calcutta":"Kolkata", "madras":"Chennai"}.get(key, key.title())

def cuisine_name(x):
    key = x.strip().lower().replace("-", " ")
    return ("fast food" if key == "fastfood" else key).title()

def chain_flag(x):
    return int(x.strip().lower() in ("yes", "y"))

def price_tier(x):
    return "Budget" if x < 300 else "Mid" if x < 600 else "Premium" if x < 1000 else "Luxe"

def clean_data():
    raw = load_csv("data/restaurants_raw.csv")
    df = drop_exact_duplicates(raw).copy()
    r = {"raw_rows":len(raw), "duplicate_rows":len(raw)-len(df), "rows_after_dedupe":len(df),
         "blank_rating":int(df.rating.isna().sum()),
         "impossible_rating":int((df.rating > 5).sum()),
         "impossible_price":int((df.price_for_two > 3000).sum()),
         "negative_orders":int((df.monthly_orders < 0).sum()),
         "distinct_city_spellings_before":count_distinct(df.city),
         "distinct_cuisine_spellings_before":count_distinct(df.cuisine),
         "noncanonical_chain":int((~df.is_chain.isin(["Yes", "No"])).sum())}
    df["city"] = df.city.map(city_name)
    df["cuisine"] = df.cuisine.map(cuisine_name)
    df["is_chain"] = df.is_chain.map(chain_flag)
    r["distinct_city_after"] = count_distinct(df.city)
    r["distinct_cuisine_after"] = count_distinct(df.cuisine)
    for column, valid, key in [("rating", df.rating <= 5, "median_valid_rating"),
                               ("price_for_two", df.price_for_two <= 3000, "median_valid_price"),
                               ("monthly_orders", df.monthly_orders >= 0, "median_valid_orders")]:
        median = df.loc[valid, column].median()
        r[key] = float(median)
        df.loc[~valid & df[column].notna(), column] = median
    r["mean_rating_observed"] = float(df.rating.mean())
    df["rating"] = df.rating.fillna(r["mean_rating_observed"])
    tier2 = int((~df.city.isin(TIER1)).sum())
    df = df[df.city.isin(TIER1)].copy()
    df["price_tier"] = df.price_for_two.map(price_tier)
    r.update({"tier1_rows":len(df), "tier2_rows_excluded":tier2,
              "chain_restaurants":int(df.is_chain.sum())})
    for tier in ["Budget", "Mid", "Premium", "Luxe"]:
        r["tier_"+tier] = int((df.price_tier == tier).sum())
    r.update({"total_monthly_orders":int(df.monthly_orders.sum()),
              "mean_monthly_orders":float(df.monthly_orders.mean()),
              "mean_rating_clean":float(df.rating.mean())})
    return df, r

if __name__ == "__main__":
    Path("outputs").mkdir(exist_ok=True)
    raw = load_csv("data/restaurants_raw.csv")
    Path("outputs/fingerprint.txt").write_text(f"restaurants_raw.csv rows = {len(raw)}\nsum of monthly_orders = {int(raw.monthly_orders.sum())}\nsum of price_for_two = {int(raw.price_for_two.sum())}\n")
    _, results = clean_data()
    keys = ["raw_rows","duplicate_rows","rows_after_dedupe","blank_rating","impossible_rating","impossible_price","negative_orders","distinct_city_spellings_before","distinct_cuisine_spellings_before","distinct_city_after","distinct_cuisine_after","median_valid_rating","median_valid_price","median_valid_orders","mean_rating_observed","tier1_rows","tier2_rows_excluded","chain_restaurants","tier_Budget","tier_Mid","tier_Premium","tier_Luxe","total_monthly_orders","mean_monthly_orders","mean_rating_clean"]
    Path("outputs/part_a_results.txt").write_text("".join(f"{k} = {fmt(results[k])}\n" for k in keys))
