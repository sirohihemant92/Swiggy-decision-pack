# KPI tree | Tier-1 monthly orders

- **North Star: monthly orders across Tier-1 listings = 480,255 orders.** Owner: Category Lead.
  - **Tier-1 listed restaurants = 1,257.** Column: count of Tier-1 listing rows. Owner: Restaurant Onboarding. More active listings can increase total orders, holding demand per listing constant.
  - **Average monthly orders per listing = 382.0644.** Formula: sum(monthly_orders) / count(listings). Owner: Category Performance. More orders per listing raises total orders without additional supply.
  - **Identity: 1257 × 382.0644 = 480254.9508 ≈ 480,255.** Difference is rounding of the printed mean.
  - **Mid-tier listings = 582.** Formula: count(price_tier == Mid). Owner: Pricing & Assortment. Increasing suitable Mid-tier coverage could expand the active catalog, but need not increase per-listing demand.
  - **Mid-tier average monthly orders = 433.1409.** Formula: mean(monthly_orders | price_tier == Mid). Owner: Category Performance. Its high throughput indicates where a catalog experiment could start.
- **Guardrails:**
  - **Mean customer rating = 4.0872/5.** Formula: mean(clean rating). Owner: Restaurant Quality. Chasing orders with poor service can lower satisfaction.
  - **Chain share = 245 / 1257 = 0.1949.** Owner: Catalog Diversity. Over-reliance on chains can narrow choice and crowd out independents.
  - **Blank-rating share in all de-duplicated rows = 109 / 1620 = 0.0673.** Owner: Data Quality. Rapid onboarding without review coverage could weaken rating reliability.

This tree is **descriptive**, explaining the observed snapshot; Part C adds a **prescriptive**, weight-sensitive cuisine ranking rather than a causal forecast.
