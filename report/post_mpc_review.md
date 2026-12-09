# Post-MPC Review: BNM, 5 Nov 2026

*Huwa Jia Wei · Written after the 3:00 PM decision on 5 Nov 2026. The original [trade pitch](trade_pitch.md) was committed on 3 Nov 2026, before the decision. Its levels were re-based on 14 Nov 2026 to the final 3 Nov FMIP closes (entry 21bp, first captured intraday at 23bp); the figures below use the re-based levels. **Corrected on 9 Dec 2026:** the alternative's figures now use SGD money-market rates for the FX hedge, and the primary's carry + roll uses BNM's end-of-day par curve; section 5 gives the outcome and the corrections.*

## 1. The decision

**BNM held the OPR at 2.75%.** This was the final MPC meeting of 2026.

Key wording in the Monetary Policy Statement:

| Theme | Statement | Read |
|---|---|---|
| Stance | The stance is "consistent with the outlook of continued price stability" | Neutral. There is no easing bias and no explicit tightening bias |
| Inflation | Headline and core inflation "expected to edge higher" in 2027 (YTD headline 1.8%, core 1.9%) | Mildly hawkish |
| Guidance | The MPC "will remain vigilant to cost pressures and domestic demand conditions" | Mildly hawkish. It keeps a hike in 2027 on the table without signalling one |
| Growth | 2026 growth expected above 5%; growth "resilient" in 2027, with the external sector a major driver | Supportive of no change |
| Risks | Downside: prolonged Middle East conflict, geopolitical tensions, tighter global financial conditions, market valuations, fiscal vulnerabilities | Matches the pitch's "pressure is external" view |

**Verdict: a hold with a mild hawkish tilt.** That is the pitch's **hold scenario (70%)**, not the hike (25%) or the cut (5%). The statement does not "open the door to hikes" in the sense the pitch named as its first "what would make us wrong" trigger, but it does not close it either.

## 2. What the playbook says to do now

| | Pitch's rule | Now |
|---|---|---|
| **Primary: MGS 5s10s steepener** (buy RM19.1m 6/31, sell RM10m 10/36) | Hold for carry + roll toward 28bp; cut at 16bp; cut on guidance that opens the door to hikes | **Hold.** Target 28bp and stop 16bp unchanged. No trigger was hit. Do not add size: hike risk has not gone away, it has moved to the first meetings of 2027 |
| **Alternative: FX-hedged MGS 7Y vs SGS 7Y** (cash-neutral switch) | Hold for the hedged pickup; target 162bp, stop 187bp | **Hold.** A hold leaves the short-rate differential, and so the hedge cost and the hedged pickup, unchanged. *(9 Dec: corrected for SGD money-market rates the pickup was about +11bp, not +70bp, so the alternative would not have been recommended.)* |

**What to watch over the next 3 months:**
- **The front end.** The hold scenario assumed 1–2Y MGS rally 2bp as the hike premium bleeds out. The "vigilant to cost pressures" wording argues that premium may stick. If 1–2Y yields do not fall and 5s10s flattens instead, the stop at 16bp does its job.
- **The next MPC.** The trade's 3M horizon now spans the first meeting of 2027. The hike scenario is still the relevant stress: –RM30.3k on the day, +RM4.9k over 3M including carry.
- **Foreign flows into the belly.** Selling that migrates from the 10Y into 3–5Y would hurt the steepener directly.

## 3. Expected P&L under the scenario that played out

From [`output/tables/scenario_pnl.csv`](../output/tables/scenario_pnl.csv). These figures are the pitch's pre-committed hold-scenario estimates, not realised P&L. Hold scenario curve shifts: 1–2Y –2bp, 3Y –1bp, 5–7Y 0bp, 10Y +1bp ([`data/mpc_scenarios.csv`](../data/mpc_scenarios.csv)).

| Trade | MPC day | 3M carry + roll | 3M total |
|---|---:|---:|---:|
| Primary: MGS 5s10s steepener | **+RM9.6k** | +RM33.2k | **+RM42.9k** |
| Alternative: FX-hedged MGS 7Y vs SGS 7Y | RM0.0k | +RM9.4k | **+RM9.4k** |

The primary's MPC-day gain is small by design: about 1bp of steepening at RM8.2k per bp. Almost all of the expected return is carry + roll. That is consistent with the post-backtest framing: a **carry trade with a catalyst, not a value trade**.

**Realised mark-to-market** (added 14 Nov 2026, from [`output/tables/post_mpc_mtm.csv`](../output/tables/post_mpc_mtm.csv)). Full revaluation at BNM FMIP and MAS closing yields ([`data/post_mpc_closes.csv`](../data/post_mpc_closes.csv)), plus carry accrued since 3 Nov:

| Close | MGS 5Y / 10Y, % | 5s10s | Primary | Alternative |
|---|---|---:|---:|---:|
| 3 Nov (entry) | 3.67 / 3.88 | 21bp | – | –RM19.4k |
| 4 Nov | 3.63 / 3.86 | 23bp | +RM16.6k | +RM1.5k |
| **5 Nov (MPC)** | 3.62 / 3.84 | 22bp | **+RM8.5k** | **–RM2.5k** |
| 6 Nov | 3.63 / 3.82 | 19bp | –RM16.2k | –RM33.7k |

- **Primary: the MPC day matched the hold scenario, the day after did not.** At the 5 Nov close the steepener was up RM8.5k (5Y –5bp, 10Y –4bp), against the scenario's +RM9.6k. But the scenario had the 10Y selling off 1bp and the belly unchanged; what happened was a rally across the curve. On 6 Nov the 10Y rallied a further 2bp while the 5Y gave back 1bp, 5s10s closed at 19bp and the trade was down RM16.2k. That is 2bp flatter than entry and 3bp above the 16bp stop, so the rule still says hold.
- **Alternative: flat on the MPC day, hurt by SGS.** The MGS 7Y benchmark rallied 10bp by 6 Nov (+RM61.0k), but SGS 7Y fell from 2.11% to 1.97% (–RM93.7k on the short). The spread was about 181bp on 6 Nov, inside the 187bp stop. Of the loss, RM19.4k comes from the SGS rally between 30 Oct (the pitch's SGS date) and 3 Nov, before the trade could have been put on.
- **Method notes.** The alternative's MGS leg is the pitch's par 7Y bond moved by the change in the FMIP 7Y benchmark; SGS 7Y is interpolated between the 5Y and 10Y benchmarks; the hedge is marked to the change in the MYR–SGD money-market differential (3M MTB vs the 20-day average of SORA). Three days is too short to judge a 3M carry trade.

## 4. What I got right, what I would change

The central call was right: a hold at 2.75%, weighted 70%, and the statement's risk list (Middle East, tighter global financial conditions, fiscal vulnerabilities) matches the pitch's view that the pressure on MGS is external, not from BNM. Recasting the steepener as a carry trade after the backtest also proved the right framing: with a plain hold, the trade's case rests on carry + roll, not on a dramatic repricing. One outcome does not validate the 70/25/5 weights, though. A hold was the consensus, so getting it right says little about the 25% hike weight. What I would change is the single "hold" bucket. The statement was a hawkish-leaning hold, and the hold scenario assumed the 1–2Y hike premium would bleed out. I would have split it into a dovish and a hawkish hold, with the hawkish hold keeping the front end unchanged, because that is the version that played out in the wording and it gives a smaller MPC-day gain. I would also have pre-written the playbook for the next meeting, since a 3M carry trade put on before a November meeting inevitably runs into the first meeting of the next year.

## 5. Outcome and corrections (added 9 Dec 2026)

**The primary reached its target.** On the BNM FMIP closes after the pitch ([`data/mgs_closes_after_pitch.csv`](../data/mgs_closes_after_pitch.csv)), 5s10s held between 19bp and 25bp until 20 Nov, when the 5Y rallied 4bp with the 10Y unchanged and the spread closed at 29bp, through the 28bp target. The 16bp stop was never touched (low 19bp, 6 Nov). Exit at the 20 Nov close:

| Entry | Entry, bp | Exit, bp | P&L, RM |
|---|---:|---:|---:|
| As first published (10Y 3.90%) | 23 | 29 | +51.9k |
| At the 3 Nov close (10Y 3.88%) | 21 | 29 | +68.3k |

The gain came from a bull steepening (5Y –14bp, 10Y –6bp from the close), the shape of the pitch's cut scenario, without a cut.

**What the review on 9 Dec corrected:**
1. **The alternative's hedge cost.** The SGD leg used the SGS 6M T-bill (1.91%), about 58bp above SGD money-market rates. With the 20-day average of SORA (1.33%) the 3M hedge costs 164.9bp, not 106.5bp, and the hedged 7Y pickup is about +11bp, not +70bp. On that number the alternative should not have been pitched.
2. **The par curve.** BNM's end-of-day YTM matrix for 3 Nov is 1–2bp below the intraday capture at 3Y and 5–30Y. The primary's 3M carry + roll is +RM33.2k, not +RM35.2k.
3. **The odds.** The pooled 3Y history mixes benchmark pairs with 5s10s means from 21bp to 32bp. In the latest full pair the bracket hit the stop first in 62% of windows and the target in 38%, below the 42% breakeven. The trade worked, but the history did not give it the edge the pitch claimed.

**Lesson:** check the money-market legs of any FX-hedged comparison against the funding market the hedge actually prices off, not the government bill curve; and condition any level-based history on the benchmark bonds in use.

---

*Sources: Monetary Policy Statement, 5 Nov 2026 (Bank Negara Malaysia, [OPR decisions](https://www.bnm.gov.my/monetary-stability/opr-decisions)), as reported by Bernama via [Malay Mail](https://www.malaymail.com/news/money/2026/11/05/no-rate-change-from-bnm-as-years-final-mpc-meeting-wraps-up/242067), [The Star](https://www.thestar.com.my/business/business-news/2026/11/05/bank-negara-keeps-opr-steady-at-275) and [The Sun](https://thesun.my/business/bnm-maintains-opr-at-2-75-as-2026-growth-seen-above-5/), 5 Nov 2026. Scenario P&L: this repo's pre-decision outputs.*
