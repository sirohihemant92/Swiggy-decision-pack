# Part B | Where the orders sit

**(a) Cuisine.** North Indian leads total monthly orders with 97,609; Biryani leads mean monthly orders per restaurant at 590.3534. Total volume reflects both listing count and productivity, so a larger catalog can lead totals without leading per-restaurant demand.

**(b) Price and cell.** Mid leads on mean orders at 433.1409, compared with Premium at 325.3695. The best cell among those with at least 10 restaurants is **Biryani | Mid**, averaging 627.2469 orders per restaurant; 26 cells qualify.

**(c) Test 1.** H0: mean(Premium) ≥ mean(Mid); H1: mean(Premium) < mean(Mid). With one-tailed Welch test and alpha = 0.05, t = -6.6342, df = 414.6393, printed p = 0.0000; **reject H0**. The evidence favours lower average orders at Premium listings. A Type I error would mean wrongly concluding Premium underperforms Mid when its true mean is at least as high.

**(d) Test 2.** H0: mean(Pizza) ≥ mean(Mughlai); H1: mean(Pizza) < mean(Mughlai). At alpha = 0.05, t = -0.0053, df = 159.8311, p = 0.4979; **do not reject H0**. This does not establish that Pizza performs at least as well, nor does it establish equality: the test did not provide enough evidence for this one-sided difference. A Type II error would be missing a real Pizza shortfall.

**(e) Lurking variable.** City-level demand could vary with price-tier mix, so these observed tier differences do not show that price itself caused orders to change.
