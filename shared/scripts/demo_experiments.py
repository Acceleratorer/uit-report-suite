"""Small deterministic teaching experiments; all inputs are synthetic."""
import argparse
import json
from pathlib import Path
from statistics import mean


def lab():
    data = [7, 2, 4, 2, 9, 0]
    ordered = sorted(data)
    return {"inputs": data, "sorted": ordered, "sum": sum(data),
            "mean": mean(data), "checks": {
                "sorted_order": all(a <= b for a, b in zip(ordered, ordered[1:])),
                "same_elements": sorted(ordered) == sorted(data),
                "sum_preserved": sum(ordered) == sum(data)}}


def technical():
    rows = [{"id":"A", "value": 3}, {"id":"B", "value": -1},
            {"id":"C", "value": 0}, {"id":"A", "value": 8},
            {"id":"D", "value": "bad"}]
    accepted, rejected, seen = [], [], set()
    for row in rows:
        if type(row["value"]) is not int or row["value"] < 0:
            rejected.append({"id":row["id"], "reason":"invalid_value"})
        elif row["id"] in seen:
            rejected.append({"id":row["id"], "reason":"duplicate"})
        else:
            accepted.append(row)
            seen.add(row["id"])
    return {"inputs": rows, "accepted": accepted, "rejected": rejected,
            "checks":{"unique_ids":len({row["id"] for row in accepted}) == len(accepted),
                      "valid_values":all(type(row["value"]) is int and row["value"] >= 0 for row in accepted),
                      "accounted_for":len(accepted)+len(rejected)==len(rows)}}


def research():
    train = [(x, 2*x+1+(-1)**x) for x in range(8)]
    test = [(x, 2*x+1+(-1)**x) for x in range(8,12)]
    mx, my = mean(x for x,y in train), mean(y for x,y in train)
    slope = sum((x-mx)*(y-my) for x,y in train)/sum((x-mx)**2 for x,y in train)
    intercept = my-slope*mx
    predictions = [intercept+slope*x for x,y in test]
    baseline = [my]*len(test)
    mae = lambda pred: mean(abs(y-p) for (_,y),p in zip(test,pred))
    return {"train":train,"test":test,"slope":slope,"intercept":intercept,
            "predictions":predictions,"baseline_predictions":baseline,
            "mae_ols":mae(predictions),"mae_baseline":mae(baseline),
            "checks":{"disjoint_x":not ({x for x,y in train}&{x for x,y in test})}}


EXPERIMENTS = {"lab-report":lab,"classic-technical":technical,"scientific-article":research}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("profile",choices=EXPERIMENTS)
    p.add_argument("output",type=Path)
    a = p.parse_args()
    with a.output.open("x",encoding="utf-8") as stream:
        json.dump(EXPERIMENTS[a.profile](),stream,ensure_ascii=False,indent=2)
