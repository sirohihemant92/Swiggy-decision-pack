# D.2 Guided run | Illustrative, not an actual fresh-chat transcript

## First message (illustrative reference)
System specification: use the role, audience, output structure, sources and guardrails in `agent/agent_spec.md`. Grounding: use the twelve sourced facts and five decision guidelines in `agent/grounding_pack.md`. Cite committed outputs, do not invent facts or claim causality. **For a compliant real run, paste both files in full here as the actual first message.**

## Second message
Which three cuisines should Swiggy's category team invest in next, and how sure are we?

## Example assistant response (constructed for comparison)
**Recommendation:** Prioritise Biryani first, then consider South Indian and Mughlai as conditional catalog pilots. Their base investment scores are 0.8050, 0.3730 and 0.2326 respectively (`outputs/part_c_results.txt`).

**Evidence:** The cleaned dataset has 1,257 Tier-1 listings and 480,255 monthly orders (`outputs/part_a_results.txt`). North Indian leads total orders at 97,609, while Biryani leads mean orders per restaurant at 590.3534 (`outputs/part_b_results.txt`). The Mid tier averages 433.1409 orders per listing, compared with 325.3695 for Premium (`outputs/part_b_results.txt`). Only Biryani remains in the top three across all four scoring scenarios (`outputs/part_c_results.txt`).

**Limits and next step:** This is one synthetic month, not a causal test. City Operations should review unmet local demand and ratings before the Category Lead approves a small onboarding pilot. The score does not guarantee incremental orders.

**Status:** This is a constructed example, not a verbatim reply from an independently run assistant. Replace with actual exact messages and reply to meet BITSoM D.2 literally.
