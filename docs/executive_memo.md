# Memo | Catalog investment priorities

**To:** Category Lead, Swiggy  
**From:** Junior Category Analyst  
**Date:** 27 December 2026  
**Subject:** Where to focus the next restaurant-sourcing review

### Problem
We need to decide which cuisines deserve more listings without confusing a large existing catalog with genuine demand per restaurant. The cleaned Tier-1 extract contains **1,257 listings** and **480,255 monthly orders**.

### Challenge
The original extract included **45 exact duplicates** and **109 blank ratings**, so I repaired the data before comparing cuisines. North Indian has the most total orders (**97,609**), but Biryani has the highest average (**590.3534 orders per restaurant**). Premium listings average **325.3695**, below Mid at **433.1409**; the specified Welch test rejects the null at 5%. This is an association, **cause unknown**.

### Resolution
Prioritise **Biryani, South Indian and Mughlai** for review, in that order. Their base scores are **0.8050, 0.3730 and 0.2326**. Only Biryani stays in the top three under every alternative weight set, so the other two should remain conditional.

The caveat is that a single synthetic monthly snapshot cannot tell us whether adding supply creates incremental orders. **Next step:** by **15 January 2027**, the Category Lead should ask City Operations to review local cuisine gaps and restaurant quality, then approve a small, measurable onboarding pilot before wider investment.
