# D.2 Verification log | Example-response audit

This checks the **illustrative guided response** in `agent/run_1.md`, not an external assistant transcript.

| Claim from illustrative guided response | Checked source and value | Verdict |
|---|---|---|
| Biryani is first | `outputs/part_c_results.txt`: pick_1 = Biryani, score = 0.8050 | supported |
| South Indian is second | `outputs/part_c_results.txt`: pick_2 = South Indian, score = 0.3730 | supported |
| Mughlai is third | `outputs/part_c_results.txt`: pick_3 = Mughlai, score = 0.2326 | supported |
| Tier-1 listings total 1,257 | `outputs/part_a_results.txt`: tier1_rows = 1257 | supported |
| Monthly orders total 480,255 | `outputs/part_a_results.txt`: total_monthly_orders = 480255 | supported |
| North Indian leads total orders | `outputs/part_b_results.txt`: top_cuisine_total_orders = 97609 | supported |
| Only Biryani is stable | `outputs/part_c_results.txt`: stable_in_all_four = Biryani | supported |
| Mid tier mean is 433.1409 | `outputs/part_b_results.txt`: mean_orders_Mid = 433.1409 | supported |

## Defects identified in the example comparison

1. The illustrative baseline recommends Chinese without dataset evidence; Chinese is not in the base top three (`outputs/part_c_results.txt`: Biryani; South Indian; Mughlai). This is an **unsupported recommendation**, not a proven factual error about real demand.
2. The illustrative baseline recommends North Indian based on broad appeal, a claim not established by the supplied data. North Indian leads total orders, but it is not a base top-three investment pick (`outputs/part_b_results.txt`; `outputs/part_c_results.txt`). This reasoning is **unsupported**.

## Three-sentence comparison
The illustrative baseline relies on general cuisine familiarity rather than computed investment scores. The illustrative guided response names the correct three picks and their scores, and flags that only Biryani is robust to the tested weights. Grounding improves traceability but cannot turn a one-month observational snapshot into evidence that adding restaurants will cause more orders.

**Submission limitation:** BITSoM specifically requires two authentic fresh-chat runs and verbatim replies. These labelled examples cannot establish that requirement; replace them with genuine transcripts and recheck the claims before submission.
