# Data dictionary

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw.csv | `restaurant_id` | Unique listing identifier | integer | Data Engineering | Exact duplicate rows (45) can inflate counts if IDs are not checked. |
| restaurants_raw.csv | `restaurant_name` | Displayed restaurant name | text | Restaurant Onboarding | Names may be repeated or misleading; never use as a unique identifier. |
| restaurants_raw.csv | `city` | City of listing | city name | City Operations | 24 raw spellings instead of 12 standardised cities. |
| restaurants_raw.csv | `cuisine` | Main cuisine | 12 canonical cuisines | Category Team | 21 raw spellings instead of 12 canonical cuisines. |
| restaurants_raw.csv | `price_for_two` | Typical meal price for two | INR | Pricing Team | 13 prices above INR 3000, replaced with valid median. |
| restaurants_raw.csv | `rating` | Customer rating | 0–5 or missing | Restaurant Quality | 109 blanks and 14 values above 5. |
| restaurants_raw.csv | `rating_count` | Number of customer ratings | count | Restaurant Quality | Small review counts may make average ratings unreliable. |
| restaurants_raw.csv | `monthly_orders` | Monthly orders per listing | orders/month | Category Analytics | 13 negative order counts. |
| restaurants_raw.csv | `is_chain` | Chain restaurant flag | Yes/No; cleaned to 1/0 | Restaurant Onboarding | 89 noncanonical flags other than exactly Yes or No. |
