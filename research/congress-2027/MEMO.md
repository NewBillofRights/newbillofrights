# The 2027 Congress and the nine amendments

*Internal research, 2026-12-08. Not for publication: the voice guide forbids naming officeholders in public copy. Use for outreach planning only.*

## What this is

A cross-reference of every member of the incoming 120th Congress (sworn in January 3, 2027) against the nine amendment issues, using four kinds of evidence, strongest first:

| Tier | Evidence | Applies to |
|------|----------|------------|
| 1 | Sponsored or cosponsored a matching bill, 118th or 119th Congress | Returning members |
| 2 | Recorded floor vote on a matching bill | Returning members |
| 3 | Signed a public pledge | Everyone |
| 4 | Own public statement on the issue | Members-elect, and returning members who were on the 2026 ballot |

**Files:**
- `members.csv`: one row per member, one column per amendment. Codes count the evidence: `B` bills, `V` votes, `P` pledge, `S` statement. `B3 S1` means three matching bills and one statement.
- `evidence.csv`: one row per piece of evidence, with the bill title, vote, pledge entry, or quoted statement, and a source link for every row.

## Headline numbers

The roster is 540 seats: 420 members with a congressional record (412 returning, 8 former members coming back), 118 members-elect, and 2 Louisiana seats still undecided. **507 members have at least one piece of evidence on at least one issue.**

Members with evidence, by party (members counted once per amendment and tier):

| Amendment | Bills R / D | Pledge R / D | Statements R / D |
|-----------|-------------|--------------|------------------|
| Campaign finance | 10 / 212 | 0 / 0 | 1 / 95 |
| Term limits | 78 / 97 | 99 / 17 | 21 / 39 |
| Redistricting | 3 / 81 | 0 / 0 | 1 / 33 |
| Pardon reform | 3 / 167 | 0 / 0 | 0 / 11 |
| Ethics | 26 / 209 | 0 / 0 | 5 / 64 |
| Lobbying | 46 / 40 | 0 / 0 | 3 / 32 |
| Executive compliance | 4 / 38 | 0 / 0 | 0 / 5 |
| Privacy | 43 / 57 | 0 / 0 | 3 / 9 |
| Thirteenth Amendment exception | 3 / 102 | 0 / 0 | 0 / 0 |

Pledge counts are zero outside term limits because U.S. Term Limits is the only group that publishes a signer list for these issues. American Promise used to publish one for campaign finance but no longer does.

A bill count is association with the issue, not support for our text. Read the bill titles in `evidence.csv` before treating a cosponsor as an ally; some matched bills push the other way.

## Where both parties are already on record

These are the bills with the most cosponsors from each party who will sit in the 2027 Congress. They are the clearest outreach openings, because members of both parties have already signed the same text.

- **Ethics, stock trading.** Restore Trust in Congress Act (H.R. 5106, 119th): 15 Republican and 95 Democratic cosponsors in the 2027 Congress. TRUST in Congress Act (H.R. 396): 6 R, 74 D.
- **Term limits.** H.J.Res. 12, the U.S. Term Limits amendment our Article 2 adopts: 67 R, 7 D. Separately, 99 Republicans and 17 Democrats in the 2027 Congress signed the U.S. Term Limits pledge; 10 R and 2 D are marked by U.S. Term Limits as having broken it.
- **Privacy.** Protect Liberty and End Warrantless Surveillance Act (H.R. 6570, 118th): 9 R, 8 D, the most even split of any issue. On the April 2024 House passage of the Fourth Amendment Is Not For Sale Act, which matches our data-purchase clause, 2027 members voted 67 R and 69 D yes, 50 R and 80 D no.
- **Lobbying.** The only issue where Republican bill activity exceeds Democratic: 46 R, 40 D. Foreign Propaganda Disclosure Act (H.R. 10166): 13 R, 3 D.
- **Campaign finance, foreign money.** Protecting Ballot Measures From Foreign Influence Act (H.R. 6738): 7 R, 1 D. Foreign money is the campaign-finance sub-issue with Republican sponsors; the constitutional-amendment resolutions are almost entirely Democratic.
- **Redistricting.** Problem Solvers Independent Commissions Act (H.R. 10380): 1 R, 4 D.
- **Pardon reform, executive compliance.** No bill in either Congress had cosponsors from both parties.

## Members-elect

Of the 118 members-elect, 73 have a public statement on at least one issue (65 D, 8 R), and 33 are on the U.S. Term Limits signer list (24 R, 9 D). Statements came from Ballotpedia's campaign themes sections, which quote the candidates' own sites and survey answers, plus campaign sites and Wikipedia; every statement was read by hand. Ballotpedia had a page for all but one member-elect and a themes section for 100 of them, so the party skew is real: Republican members-elect mostly campaigned on other issues. Their statements here are on term limits (5) and the stock-trading ban (3).

Notable for outreach:
- **Shannon Taylor (D-VA)** frames pardon limits as a response to abuse by both parties, naming one president from each, which is the foundation's own framing.
- **Sam Forstag (D-MT)** pledges to ban warrantless federal purchase of phone data, which mirrors the privacy amendment's data-purchase clause.
- **John Cowan, Mark Teixeira, Jim Schwartzel (R)** campaigned on congressional term limits; **Michael Alfonso, John Cowan, Houston Gaines (R)** on a congressional stock-trading ban.

One statement runs against an amendment: Paul LePage has called for abolishing Maine's legislative term limits.

## Returning members' campaign statements

Every returning member who was on the 2026 ballot (331 House members, 22 senators) was checked against Ballotpedia's campaign themes; 322 pages had real campaign text. 78 returning members state a position on at least one issue (105 D rows, 24 R).

Republican positions beyond term limits, worth knowing for cross-party outreach:
- **Privacy:** Tom Emmer (R-MN) on Fourth Amendment limits on government; Riley Moore (R-WV) on keeping "the surveillance state" at bay; Nick Begich III (R-AK) opposes a central bank digital currency on surveillance grounds.
- **Lobbying:** Anna Paulina Luna (R-FL) supports banning former members and staff from lobbying; Mike Kennedy (R-UT) a lobbying cooling-off period and stock-trading transparency.
- **Ethics:** Ken Calvert (R-CA) criticizes congressional insider trading.
- **Term limits:** 21 Republicans state support, several noting they signed the pledge.

Members on the other side: Rashida Tlaib (D-MI) and Mark DeSaulnier (D-CA) oppose term limits; Keith Self (R-TX) supports them in principle but worries staff would gain power.

Elaine Luria (D-VA), like Shannon Taylor among members-elect, frames pardon abuse as a problem in both parties.

## How it was built

1. **Roster.** Wikipedia's 120th Congress article, matched to the official congress-legislators dataset by Wikipedia title, then by last name and state. Five same-surname successors (for example, Stefany Shaheen succeeding Jeanne Shaheen) were caught and kept as members-elect.
2. **Bills.** GovInfo bulk bill-status files for every House and Senate bill and joint resolution in the 118th and 119th Congresses, about 34,000. Titles matched against per-amendment patterns, then every match reviewed by hand; 42 bill-to-amendment matches were excluded as false (for example, "Stop Comstock Act" matching "stock"). Sponsor and cosponsor IDs come straight from the official records; withdrawn cosponsorships are excluded.
3. **Votes.** Every recorded floor vote on a matched bill, pulled from the House Clerk and Senate roll-call records. Only privacy bills reached a floor vote. The Fourth Amendment Is Not For Sale vote is classified; the four Section 702 reauthorization votes are recorded but not labeled for or against, because 702 is foreign-targeted collection and the mapping to our text is not clean.
4. **Pledges.** U.S. Term Limits' published list of 120th Congress signers, matched by state, district, and name. All 11 first-name differences were checked and are legal-name versus usual-name pairs.
5. **Statements.** Ballotpedia campaign themes (fetched with Firecrawl, one page per member), campaign and official sites, and Wikipedia, searched by phrase and then read. Rows that only mention a topic, like a district being redrawn, were dropped.

## Gaps and caveats

- **The roster is unofficial** until the House Clerk and Senate publish the sworn-in membership on January 3. Rerun the roster step then. Louisiana's 5th and 6th districts are undecided, and the Puerto Rico delegate is not included. The five other delegates are listed under their territories.
- **Statements were not checked for the 67 senators who were not on the 2026 ballot.** They all have bill and vote records. Ballotpedia carries campaign themes only from their last race (2022 or 2024), so a later pass could add them for about 70 Firecrawl credits.
- **31 returning members' Ballotpedia pages held only boilerplate**, and the 2026 campaign themes of members who ran unopposed or lightly contested are often thin.
- **One member-elect has no statement source:** Robert White, the D.C. delegate, has no Ballotpedia page under that title.
- **American Promise no longer publishes candidate pledge signers.** Its listing page now redirects to the citizen pledge form.
- **Wikipedia-sourced statements are secondary.** Each is labeled; check the article's cited source before quoting it.
- **Bill direction is not auto-classified.** A cosponsor of a bill limiting nationwide injunctions is associated with the executive-compliance issue but not aligned with our text. The bill title is in every row.

## Sources

Wikipedia, "120th United States Congress" (fetched 2026-12-08) · unitedstates/congress-legislators · GovInfo BILLSTATUS bulk data, 118th and 119th Congresses · House Clerk and Senate roll-call XML · U.S. Term Limits, "Candidates for 120th Congress Who Signed the Pledge" (cached, see `research/cache/index.jsonl`) · members-elect campaign and official sites · Wikipedia member articles.
