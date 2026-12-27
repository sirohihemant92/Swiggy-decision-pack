# Grounding pack

## Verified business facts

1. **Tier-1 listings:** 1257. Source: `outputs/part_a_results.txt`.
2. **Tier-1 monthly orders:** 480255. Source: `outputs/part_a_results.txt`.
3. **Mean rating:** 4.0872. Source: `outputs/part_a_results.txt`.
4. **Blank ratings in deduplicated data:** 109. Source: `outputs/part_a_results.txt`.
5. **Highest total-orders cuisine:** North Indian: 97609. Source: `outputs/part_b_results.txt`.
6. **Highest mean-orders cuisine:** Biryani: 590.3534. Source: `outputs/part_b_results.txt`.
7. **Highest mean-orders tier:** Mid: 433.1409. Source: `outputs/part_b_results.txt`.
8. **Best qualifying cell:** Biryani | Mid: 627.2469. Source: `outputs/part_b_results.txt`.
9. **Premium vs Mid test:** p = 0.0000; reject H0 = yes. Source: `outputs/part_b_results.txt`.
10. **Pizza vs Mughlai test:** p = 0.4979; reject H0 = no. Source: `outputs/part_b_results.txt`.
11. **Base investment picks:** Biryani; South Indian; Mughlai. Source: `outputs/part_c_results.txt`.
12. **Stable pick:** Biryani. Source: `outputs/part_c_results.txt`.

## Decision guidelines

1. Use the base weighted z-score for initial prioritisation; do not confuse total orders with mean orders per restaurant.
2. Test robustness against demand, quality and headroom weights before describing a pick as stable.
3. Treat p < 0.05 as evidence against the specified null only, not proof of cause or a practical uplift.
4. Do not allocate budget on a score alone: check city-level availability, quality and incremental demand first.
5. The score penalises the existing restaurant count as a proxy for crowding, not a measured supply-demand gap.

## Guardrails

- No customer or employee personally identifiable information in cloud prompts; use only synthetic aggregate data.
- Cite the exact committed file for every quantitative claim and abstain when a figure is absent.
- No autonomous onboarding, spending or claim that a test proved equality or causality.
