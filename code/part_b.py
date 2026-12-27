import sys
sys.path.insert(0, ".")
from pathlib import Path
from helpers import fmt, welch_test
from part_a import clean_data
import pandas as pd

def analysis():
    df, _ = clean_data()
    def grouped(key):
        g = df.groupby(key)
        return pd.DataFrame({"restaurants":g.monthly_orders.count(), "total_orders":g.monthly_orders.sum(), "mean_orders":g.monthly_orders.mean(), "mean_rating":g.rating.mean()})
    cuisine = grouped("cuisine").sort_values("total_orders", ascending=False)
    tier = grouped("price_tier").drop(columns=["mean_rating"]).sort_values("mean_orders", ascending=False)
    df["cell"] = df.cuisine + " | " + df.price_tier
    cells = grouped("cell")[["restaurants","mean_orders"]]
    cells = cells[cells.restaurants >= 10].sort_values("mean_orders", ascending=False)
    cuisine.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tier.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    cells.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")
    by_mean = cuisine.sort_values("mean_orders", ascending=False)
    r = {"top_cuisine_by_total_orders":cuisine.index[0], "top_cuisine_total_orders":int(cuisine.total_orders.iloc[0]),
         "top_cuisine_by_mean_orders":by_mean.index[0], "top_cuisine_mean_orders":float(by_mean.mean_orders.iloc[0]),
         "top_price_tier_by_mean_orders":tier.index[0]}
    for t in ["Budget","Mid","Premium","Luxe"]:
        r["mean_orders_"+t] = float(tier.loc[t,"mean_orders"])
    r.update({"cells_with_10_or_more":len(cells),"best_cell":cells.index[0],"best_cell_mean_orders":float(cells.mean_orders.iloc[0])})
    for i, (column, a, b) in enumerate([("price_tier","Premium","Mid"),("cuisine","Pizza","Mughlai")],1):
        result = welch_test(df.loc[df[column]==a,"monthly_orders"],df.loc[df[column]==b,"monthly_orders"])
        for k, v in zip(["mean_a","mean_b","t","df","p_one_tail"],result):
            r[f"test{i}_{k}"] = float(v)
        r[f"test{i}_reject_h0"] = bool(result[-1] < .05)
    return cuisine, tier, cells, r

if __name__ == "__main__":
    _, _, _, r = analysis()
    keys = ["top_cuisine_by_total_orders","top_cuisine_total_orders","top_cuisine_by_mean_orders","top_cuisine_mean_orders","top_price_tier_by_mean_orders","mean_orders_Budget","mean_orders_Mid","mean_orders_Premium","mean_orders_Luxe","cells_with_10_or_more","best_cell","best_cell_mean_orders"]
    keys += [f"test{i}_{k}" for i in [1,2] for k in ["mean_a","mean_b","t","df","p_one_tail","reject_h0"]]
    Path("outputs/part_b_results.txt").write_text("".join(f"{k} = {fmt(r[k])}\n" for k in keys))
