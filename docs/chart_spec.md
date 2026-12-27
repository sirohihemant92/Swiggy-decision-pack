# Chart specifications | Text only

## 1. Where are the orders concentrated?
**Question:** Which cuisines contribute the most orders? **Type/rule:** Horizontal bars, category comparison. **Axes:** x = monthly orders (orders/month), y = cuisine. **Baseline:** zero, so bar lengths are proportional and do not exaggerate differences (lie factor target 1). **Colour:** single colour-blind-friendly blue hue, with Biryani highlighted in orange; avoid rainbow.

| Cuisine | Restaurants | Monthly orders | Mean orders/restaurant |
|---|---:|---:|---:|
| North Indian | 192 | 97609 | 508.3802 |
| Fast Food | 155 | 72194 | 465.7677 |
| Biryani | 116 | 68481 | 590.3534 |
| South Indian | 122 | 53990 | 442.5410 |
| Chinese | 141 | 53622 | 380.2979 |
| Pizza | 97 | 32215 | 332.1134 |
| Mughlai | 75 | 24917 | 332.2267 |
| Desserts | 96 | 21060 | 219.3750 |
| Street Food | 72 | 20337 | 282.4583 |
| Bakery | 70 | 16951 | 242.1571 |
| Continental | 65 | 10464 | 160.9846 |
| Healthy Bowls | 56 | 8415 | 150.2679 |

Source: `outputs/part_b_cuisine_table.csv`.

## 2. Which price tier is productive?
**Question:** Which price tier has the highest average orders per restaurant? **Type/rule:** Ordered bars, category comparison. **Axes:** x = price tier, y = mean monthly orders per restaurant (orders/month/restaurant). **Baseline:** zero, to avoid exaggerating the Mid advantage. **Colour:** one sequential blue saturation scale ordered by mean value, with labels for accessibility.

| Price tier | Restaurants | Monthly orders | Mean orders/restaurant |
|---|---:|---:|---:|
| Mid | 582 | 252088 | 433.1409 |
| Budget | 427 | 154358 | 361.4941 |
| Premium | 203 | 66050 | 325.3695 |
| Luxe | 45 | 7759 | 172.4222 |

Source: `outputs/part_b_tier_table.csv`.

## 3. Which cuisines merit incremental catalog review?
**Question:** How does the weighted investment score rank cuisines? **Type/rule:** Diverging horizontal bars, comparison around a meaningful zero. **Axes:** x = unitless weighted z-score, y = cuisine. **Baseline:** zero, because scores can be negative; truncating it would exaggerate differences. **Colour:** accessible blue for positive and orange for negative, with numeric labels; no rainbow.

| Cuisine | Score (unitless) |
|---|---:|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |
| Bakery | 0.1634 |
| North Indian | 0.0914 |
| Pizza | -0.1612 |
| Healthy Bowls | -0.2448 |
| Fast Food | -0.2628 |
| Street Food | -0.2928 |
| Chinese | -0.3842 |
| Continental | -0.5259 |

Source: `outputs/part_c_scores.csv`.

## Dashboard interaction
Use a **tiled** layout with cuisine orders on the left, price-tier productivity on the upper right and investment ranking below it. Selecting a cuisine in chart 1 should filter a future cuisine-price detail view; the three fixed summary charts remain clearly labelled as all-cuisine benchmarks, so users do not mistake filtered values for committed totals. Give the reader a city filter (default: all eight Tier-1 cities), but mark city-specific views as requiring recomputation from the cleaned table; the committed tables above represent the all-city view.
