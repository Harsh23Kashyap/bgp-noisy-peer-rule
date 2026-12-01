# Gap: A First Look into Long-lived BGP Zombies (IMC 2025)

## Demonstrated

- On 18 days of RIPE RIS raw updates (June 2024) for the authors' own IPv6 beacons (one new /48 inside 2a0d:3dc1::/32 every 15 minutes, withdrawn 15 minutes later), 6.6% of beacon announcements (108 outbreaks) still had a zombie route at some RIS peer 90 minutes after withdrawal, and about 2% (34) at 180 minutes, once three noisy peers were removed (Section 5, Fig. 2).
- Three peer routers at rrc25 (AS211380 and AS211509) held zombies for 6.88% to 9.91% of announcements (Table 5). With them kept, the count at 3 hours is above 170 outbreaks.
- Assumptions: a peer is stuck if its last update before the threshold is not a withdrawal; each 4-hour interval starts from no state; RouteViews is not used; IPv6 only.
- Section 3 also shows that RIS beacon aggregator timestamps remove double counting (21.36% fewer outbreaks overall, Table 1).

## Reproducible here

- Fig. 2 at reduced scale: RIS archives are public and pybgpkit-parser 0.25.0 parses them. One rrc25 update file holds the beacon traffic (548 beacon elements from 52 peers in updates.20240605.1200.gz).
- Not reproducible here in the time budget: all RIS collectors for 18 days (about 670 peers), and the one-year RIB-dump lifespan study (Fig. 3).
- No author code exists; the rule is reimplemented from Sections 3.1 and 5.

## Weakness

- The noisy-peer exclusion is chosen by hand. The paper names three routers after looking at the outcome, and the headline 6.6% depends on that list (16% without it, read from Fig. 2). There is no stated rule a later study could apply to a new period or new collectors.
- The outbreak rule counts a re-announced route as stuck (the rise after 160 minutes in Fig. 2 comes from routes that were withdrawn and came back), so the curve mixes stuck and resurrected routes.
- Session resets (STATE messages) are used in Section 3.1; Section 5 does not say whether they are used.

## Prior work

- The prior study replicated in Section 3 (Fontugne et al., RIS beacons, cited as [4]) also removed a noisy peer (AS16347 at rrc21, about 42.8% zombie probability against 1.58% average) by inspection, so a hand-picked exclusion is the existing practice in this line.
- No automated noisy-peer rule appears in the parts of the paper read (pages 1 to 6 in full, 7 to 9 skimmed). A literature search was not run at quick depth.

## Outcomes

- Useful: a per-peer rule fixed before looking at the evaluation days selects exactly the three named rrc25 peers, and the rule-excluded curve matches the paper-list curve within one outbreak at every threshold. That makes the exclusion a stated, reusable rule.
- Tie: the rule selects the three peers plus at most one more, or misses one, and the curve stays within the margin. The rule then works for the curve but not as a peer identifier.
- Failure: the rule selects two or more peers outside the list or misses two or more listed peers, or the per-peer rates are not separated (the named peers do not reach 4.5% on these days). Then the hand-picked list does not follow from a simple rate rule on this data.
