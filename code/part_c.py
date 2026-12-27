import sys
sys.path.insert(0, ".")
from pathlib import Path
from helpers import fmt
from part_b import analysis

def scores():
    cuisine, _, _, _ = analysis()
    z = cuisine[["mean_orders","mean_rating","restaurants"]].apply(lambda col:(col-col.mean())/col.std())
    z.columns = ["z_mean_orders","z_mean_rating","z_restaurants"]
    def rank(weights):
        return (z * weights).sum(axis=1).sort_values(ascending=False)
    base = rank([.5,.3,-.2])
    table = z.copy()
    table["score"] = base
    table = table.loc[base.index]
    table.to_csv("outputs/part_c_scores.csv",index_label="cuisine",float_format="%.4f")
    r = {}
    for i in range(3):
        r[f"pick_{i+1}"] = base.index[i]
        r[f"pick_{i+1}_score"] = float(base.iloc[i])
    alternatives = {"demand":[.7,.2,-.1],"quality":[.3,.5,-.2],"headroom":[.4,.2,-.4]}
    tops = []
    for name,weights in alternatives.items():
        top = list(rank(weights).index[:3]); tops.append(set(top))
        r["top3_"+name] = "; ".join(top)
    stable = [x for x in base.index[:3] if all(x in s for s in tops)]
    r["stable_in_all_four"] = "; ".join(stable) if stable else "none"
    r["count_stable_in_all_four"] = len(stable)
    return cuisine,table,r

if __name__ == "__main__":
    _, _, r = scores()
    keys = ["pick_1","pick_2","pick_3","pick_1_score","pick_2_score","pick_3_score","top3_demand","top3_quality","top3_headroom","stable_in_all_four","count_stable_in_all_four"]
    Path("outputs/part_c_results.txt").write_text("".join(f"{k} = {fmt(r[k])}\n" for k in keys))
