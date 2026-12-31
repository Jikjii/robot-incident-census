# Build log

## 2026-10-12 (America/New_York): setup
- Repo skeleton: methodology, schema, validator, tests and CI.
- Incidents: 0. The weekly keeper's first run backfills verified incidents since January 1, 2025.
- Next: the first backfill, then the first TODO item (openFDA).

## 2026-10-12 (America/New_York): first backfill
- Incidents added: 23 (RIC-2025-001 to 013, RIC-2026-001 to 010), covering January 2025 to September 2026. Total: 23.
- Mix: 12 robotaxi, 5 surgical, 3 delivery, 2 service (robotic pool cleaners), 1 industrial. 12 rows rest on tier A records (NHTSA, FDA, CPSC); 11 on tier C news.
- Not added for now: no humanoid, cobot or warehouse incident had a source with a confirmed date in range. The viral Unitree G1 "clown" kick of a child (Futurism, June 2026) has no incident date. The Figure AI whistleblower suit (Nov 2025) describes a risk, not a dated event. The Waymo "KitKat" cat death (Oct 2025) was skipped because the harm column has no category for animals.
- TODO: openFDA pull blocked. api.fda.gov couldn't be reached from the agent's environment, so I added a note under the item and didn't build it.
- Needs Geraldo's decision:
  1. Recalls whose sources report no injury are rows with harm `none`, dated to when the firm started the recall (FDA/CPSC) or to the first incident in the chronology (NHTSA). Is that the convention you want?
  2. `under_investigation` was set when the cited source said an investigation was open (NHTSA PE25013 and the Santa Monica PE, OSHA at Palermo's, Nevada Highway Patrol, Wuhan). Those statuses reflect the source date, so later runs should recheck them.
  3. Zoox's injuries to test-vehicle occupants (RIC-2025-001, -005) come from OSHA data as reported by TechCrunch and count as automated-driving testing. Do you want to keep them in scope?
  4. Some NHTSA, CNBC and news URLs that were linked from other pages, or built by hand, couldn't be opened from this environment. Only pages that opened are cited, so several rows cite news (tier C) even though an official record probably exists.

## 2026-10-12 (America/New_York): weekly run (manual fire)
- The trigger said `data/incidents.csv` held only a header. That's true on `main` but not on `census/next`, which already had the 23 backfill rows in open PR #1. So I didn't repeat the backfill and ran the 14-day window instead.
- Incidents added: 1 (RIC-2026-011, humanoid, Colombia, Oct 2026). Total: 24.
- Correction: RIC-2026-001 now cites NHTSA PE26001 first and is tier A.
- TODO: openFDA is still blocked (see the note under the item), so no TODO commit.
- Needs Geraldo's decision:
  1. Two verified incidents fell just outside the 14-day window and the backfill missed them, so I didn't add them. Should they go in? They are the DePuy Synthes/Medos Velys robotic-assist station FDA Class II recall (initiated 2026-07-23; the arm may move unintentionally; https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=221615) and a humanoid that kicked at a customer and staff at a store in Russia on 2026-08-31 with no injuries (Men's Journal).
  2. RIC-2026-011 cites only one Colombian outlet, and the robot's maker isn't named.

## 2026-10-12 (America/New_York): review decisions applied
- Geraldo's decisions are now in METHODOLOGY.md: recalls with no reported injury count, with harm `none`, dated to when the recall started (for NHTSA, the first incident in the chronology); injuries to people on board test vehicles are in scope, so RIC-2025-001 and -005 stay; recalls must concern how the robot senses, decides or moves.
- Removed: RIC-2025-003 and RIC-2026-006 (robotic pool-vacuum battery and charger recalls). Their IDs are retired.
- Added: RIC-2026-012, the VELYS robotic-assist station recall (FDA Z-3088-2026). Total: 23.
- RIC-2026-011 now has a second source (Noticias RCN).
- Not added: the Saratov store humanoid (video posted 2026-09-01). Its sources don't confirm the date, an injury or any damage, no regulator or operator documented a near miss, and Tom's Guide suggests the scene was staged, so it doesn't meet the incident definition.
- TODO: no item done; openFDA is still blocked.
- Needs Geraldo's decision: how to unblock openFDA (network access for the agent, or a GitHub Action that runs the pull), and whether weekly runs should recheck `under_investigation` rows.

## 2026-10-14 (America/New_York): weekly run
- Window: incidents reported 2026-09-30 to 2026-10-14. About 40 web calls.
- Incidents added: 2. Total: 25.
  - RIC-2026-013: a driverless Waymo in Tampa reportedly turned into oncoming traffic on a temporary one-way street (2026-10-04). Waymo confirmed it entered the street. No collision. Coded `near_miss` because the operator documented it.
  - RIC-2026-014: NHTSA opened defect petition DP26010 (2026-10-09) on alleged Tesla robotaxi speeding in active school zones. No crashes.
- TODO done: openFDA pull. api.fda.gov is reachable now. `python -m census openfda` wrote 83 injury and death reports (product code NAY, received 2026-09-14 to 2026-10-14) to `data/candidates/openfda.csv` for review. None of them were added to the census.
- Not added:
  - Tesla Cybercab with a torn-off door panel in Philadelphia (around 2026-10-07): only Reddit photos, and Electrek says it was most likely human-driven.
  - Humanoid robot that touched a 16-year-old girl in Cologne (2026-10-10): police are investigating whether two young people were controlling it, the harm doesn't fit a harm class, and it involves a minor.
  - Statesman report of "Texas' first fatal autonomous vehicle collision": the page couldn't be opened, so the date and details are unverified.
- Needs Geraldo's decision:
  1. Dating a regulatory action that has no dated incident: RIC-2026-014 uses the date NHTSA opened the file. Is that the convention you want? It cites news (tier C) because the NHTSA PDF (INOA-DP26010) couldn't be opened from here.
  2. Should the openFDA pull also cover other product codes? OLO covers Mako, ROSA, Mazor and VELYS but also includes non-robotic navigation systems.
  3. A missed backfill candidate: a Coco delivery robot was hit by an LAFD ambulance in Hollywood (about 2026-01-23, no injuries, CBS LA). Should it be added?
  4. The Statesman fatality report needs a source that opens. Should a later run try again?

## 2026-10-21 (America/New_York): weekly run
- Window: incidents reported 2026-10-07 to 2026-10-21. About 45 web calls. `census/next` was already up to date with `main`, so the rebase was a no-op.
- Incidents added: 1. Total: 26.
  - RIC-2026-015: Tesla reported to NHTSA its first Cybercab crash (SGO report 13781-16672, August 2026, Austin): with the ADS engaged and a safety monitor aboard, it drove into a water-filled pothole at up to 5 mph. Property damage only. Tier A (NHTSA SGO ADS file, published in mid-October).
- TODO done: NHTSA pull. `python -m census nhtsa` reads only the ADS crash-report file and wrote 185 reports submitted August to October 2026 to `data/candidates/nhtsa.csv` for review. None of them were added to the census.
- Not added:
  - Tesla crashes while a remote operator was driving (Electrek, 2026-10-15; SGO 13781-16678 Dallas and 13781-16679 Austin, both August 2026, property damage only). A remote human was in control, which looks like "a human is driving" under the methodology, so I left them out.
  - Waymo Houston barrier-wall crash (SGO 30270-16552, September 2026, test driver hospitalized with minor injuries). The report says the test driver had switched to manual mode before impact.
  - Delivery-robot biometric lawsuits in Chicago (Block Club, 2026-10-16), a Philadelphia protester arrested for blocking a robot (2026-10-14), and the Cologne humanoid (already declined last week): no physical harm from the robot.
- Needs Geraldo's decision:
  1. Remote-operator crashes: are robotaxi crashes while a remote human drives in scope, or out like driver assistance?
  2. The SGO ADS file is a rolling download (it currently covers submissions from June 2025). RIC-2026-015 cites it with the report ID in the summary. Is that citation style OK, given that older periods move to archive files?
  3. Verified backfill candidates that fell outside the window (not added):
     - Waymo, Dallas, August 2026: a pedestrian struck by an SUV was thrown into a slowing Waymo and died (SGO 30270-16196). This is the Statesman's "Texas' first fatal autonomous vehicle collision" from last week's open question. The Waymo didn't cause the impact.
     - Waymo, Tempe, September 2025: a motorcycle fatality (SGO 30270-11713). Not yet reviewed in detail.
     - Avride: NHTSA PE26003, opened 2026-05-06, covering 16 crashes in Dallas and Austin, 1 alleged minor injury (https://static.nhtsa.gov/odi/inv/2026/INOA-PE26003-14280.pdf).
     - Hellobike robotaxi struck two pedestrians in Zhuzhou, China, December 2025 (Yicai, CarNewsChina). Not yet opened.
     - Västtrafik/Karsan autonomous bus rear-ended by a tram in Gothenburg, 2026-05-25, no injuries (Startup Fortune citing Reuters).

## 2026-10-28 (America/New_York): weekly run
- Window: incidents reported 2026-10-14 to 2026-10-28. About 30 web calls. `census/next` was already up to date with `main`, so the rebase was a no-op.
- Incidents added: 1. Total: 27.
  - RIC-2026-016: in Tallinn on 2026-10-26, a Bolt delivery robot made by Starship reportedly entered a crossing on a red light. A city bus braked hard and hit it, and up to nine passengers were hurt (per operator TLT). The robot left the scene, and Starship opened an internal investigation. Evidence is `under_investigation`. Tier C (ERR, DPA via Yahoo).
- TODO: OSHA pull blocked. www.osha.gov returns 403 (CloudFront) to this environment, and data.dol.gov's API needs a key. I added a note under the item and didn't build it.
- Not added:
  - Unitree H2-X lost a leg after a side flip at a Hangzhou demo (2026-10-22): no injury and no damage beyond the robot itself.
  - CMR Surgical Versius console recall Z-2717-2026 (Secure Boot not enabled): a cybersecurity issue that doesn't affect how the robot senses, decides or moves.
  - KXAN/Statesman "Austin hits 249 robotaxi wrecks" (2026-10-27): aggregate SGO counts. Its newest individual crashes (Zoox and Tesla, August 2026) are already in `data/candidates/nhtsa.csv`, and none has a causal account.
- Needs Geraldo's decision:
  1. OSHA: give the agent network access to osha.gov, or provide a DOL API key (for example as an Actions secret)?
  2. A verified candidate outside the window: a worker died on 2026-09-25 after an automatically operating robotic arm in a product-loading system struck him on 2026-09-21 at Ottogi SF's plant in Goseong, South Korea. A co-worker reportedly switched the arm's power back on. The Ministry of Employment and Labor and the police are investigating (Nocut News, 2026-09-29: https://en.nocutnews.co.kr/news/6584202). Should it be added?
  3. RIC-2026-016 cites Starship as the maker (DPA), while ERR calls it a Bolt robot. The company column shows both.

## 2026-11-11 (America/New_York): weekly run
- Window: incidents reported 2026-10-28 to 2026-11-11 (there is no 2026-11-04 entry, so this covers both weeks). About 50 web calls. `census/next` was already up to date with `main`, so the rebase was a no-op.
- Incidents added: 3. Total: 30.
  - RIC-2026-017: NHTSA recall query RQ26006 (announced 2026-11-09) into whether Waymo's December 2025 school-bus recall worked, covering 2,895 vehicles. Dated to the month (2026-11) because only a secondary outlet gives the opening day ("Friday", 2026-11-06). Tier C (Reuters via Claims Journal, Drive Tesla Canada). The NHTSA PDF (https://static.nhtsa.gov/odi/inv/2026/INOA-RQ26006-19477.pdf) couldn't be opened from here.
  - RIC-2026-018: Punggol, Singapore, 2026-11-05: a Grab (WeRide) autonomous test vehicle passed close in front of a girl crossing on a green signal; the safety operator took over. LTA cited preliminary vehicle data, so evidence is `logs_cited`. LTA paused Grab's testing at such junctions. No injuries. Tier C (Straits Times via The Star, Mothership).
  - RIC-2026-019: Punggol, Singapore, 2026-11-05: a ComfortDelGro (Zig) autonomous test vehicle making a U-turn reportedly nearly hit an oncoming car (dashcam video). LTA is investigating and paused U-turn testing there. Tier C (Mothership, Goody Feed).
- TODO: OSHA is still blocked (www.osha.gov returned 403 again), so I took the next item. Done: EU Safety Gate pull (`python -m census safetygate`). The first pull (2026-09-12 to 2026-11-11) found no non-toy robot alerts, so `data/candidates/eu_safety_gate.csv` holds only its header. It matches product names only; a full-year pull is too slow to run in one session.
- Not added:
  - Waymos stalled in king-tide floodwater in San Diego (late October 2026, The Auto Wire): no harm, no regulator record, and no exact date.
  - Starship robot lawsuit by an ASU parking attendant (KJZZ, July 2026): the incident was in 2023, before the census starts.
  - Waymo fleeing a CHP slowdown into a construction lane on a San Francisco freeway (May 2026, Mydrivers via Sina, 2026-11-11): old, no harm. Waymo's freeway pause was already reported in May.
- Needs Geraldo's decision:
  1. Backfill candidates found this week, outside the window (not added):
     - Zoox, San Francisco, 2026-01-17: a Zoox robotaxi hit a car door being opened into its path, injuring the person's hand; SFPD investigated (TechCrunch 2026-01-28, Mission Local). Sources name the injured person, so a row would have to leave that out.
     - Grab/WeRide, Punggol, 2026-01-17: a shuttle hit a road divider during a human takeover (LTA media statement: https://www.lta.gov.sg/content/ltagov/en/newsroom/2026/1/news-releases/lta-media-statement-incident-edgedale-plains-17-jan-26.html). A human was driving at impact, so it may be out of scope.
  2. Singapore shuttles with a safety operator on board are coded `robotaxi` (automated-driving testing). Is that the type you want, or should autonomous shuttles get their own?
  3. Earlier questions in this log (remote-operator crashes, the Ottogi SF arm fatality, OSHA access) are still open.

## 2026-11-19 (America/New_York): weekly run
- Window: incidents reported 2026-11-05 to 2026-11-19. About 35 web calls. `census/next` was already up to date with `main`, so the rebase was a no-op.
- Incidents added: 2. Total: 32.
  - RIC-2026-020: on 2026-11-11 the California DMV barred Waymo from driverless freeway operation and testing, calling its freeway operations "an imminent hazard to public safety" after repeated entries into active construction zones (three Waymos in a US-101 closure near Burlingame; one trying to get around a CHP traffic break on I-280). Waymo paused driverless freeway rides nationwide and said there were no injuries or collisions. Dated to the order, like RIC-2026-014. Tier C (ABC News, Fortune). I couldn't find the DMV's own notice online.
  - RIC-2026-021: San Diego, Monday 2026-11-16: a driverless Waymo stopped on the trolley tracks at the County Center/Little Italy station as the gates came down. After its two passengers got out, it reportedly reversed through a crossing gate, breaking its rear window. MTS confirmed it and is investigating. No injuries. Tier C (KFMB News 8 via Yahoo). Evidence is `unknown`: the only video is a bystander's.
- TODO: OSHA is still blocked (www.osha.gov returned 403 again), so I took the next item. Done: the weekly GitHub Action (`.github/workflows/weekly.yml`, plus `python -m census newcandidates` for the issue body). It hasn't run on GitHub yet. The first run will list every existing candidate as new only if `data/candidates/` is empty on the branch; otherwise only new keys are listed.
- Not added:
  - Phoenix, 2026-11-16: an SUV reportedly going over 80 mph hit a Waymo stopped at a light at 20th and Van Buren. The Waymo was pushed into a second Waymo, and three people were hospitalized, one critically (azfamily, FOX 10). Police are investigating, and Waymo gave them video. The robot didn't cause the impact, the same open question as the Dallas fatality.
  - Tesla Cybercab crashes in the latest SGO release (Electrek, 2026-11-16): the four ADS crashes (Austin, August to September 2026) are at or below 5 mph with no injuries and no causal account. The other four are Level 2 test-driver reports, which are out of scope.
- Needs Geraldo's decision:
  1. Should the weekly Action commit candidates straight to `census/next`, the branch this agent also pushes to? A plain push can fail if both land at once (it never force-pushes). A separate `census/candidates` branch would avoid that.
  2. Robots that are struck and don't cause the impact (Phoenix 2026-11-16, Dallas August 2026): in or out?
  3. Earlier questions in this log (remote-operator crashes, the Ottogi SF arm fatality, OSHA access, the shuttle type) are still open.

## 2026-11-25 (America/New_York): weekly run
- Window: incidents reported 2026-11-11 to 2026-11-25. About 25 web calls. `census/next` was already up to date with `main`, so the rebase was a no-op.
- Incidents added: 2. Total: 34.
  - RIC-2026-022: Waymo recall 26E086 (4,488 driverless vehicles, filed 2026-11-19): eight Waymos entered freeway lanes closed by cones, CHP traffic breaks or construction vehicles between 2026-10-01 and 2026-11-06, and three more on 2026-11-09 after Waymo had narrowed its freeway scope. No collisions or injuries. Dated to the month (2026-10) because the Part 573 chronology gives a range, not the first day. Tier A (Part 573 report), plus Reuters via US News. This is separate from RIC-2026-020 (the California DMV order).
  - RIC-2026-023: Waymo recall 26E087 (4,488 vehicles, received 2026-11-20): vehicles may fail to stay stopped for police hand signals. Dated 2026-05-08, the collision Reuters says prompted it (a Waymo followed an officer's directions while the officer was briefly obstructed). NHTSA hadn't posted the Part 573 report, so the chronology, city and harm of that collision are unconfirmed; `harm` is `unknown`. Tier A (NHTSA recalls API record), plus Reuters via US News.
- TODO: OSHA is still blocked (www.osha.gov returned 403 again; enforcedata.dol.gov now redirects to data.dol.gov, which needs the key), so I noted that and took the next item. Done: the site (`python -m census site` writes `docs/index.html`). A test now fails if the page is stale, so every data change has to be followed by `python -m census site`.
- Not added:
  - Phoenix, 2026-11-20: an unoccupied Waymo crept through police tape into a crash scene at 19th and Glendale avenues; an officer stopped it and Waymo support backed it out (FOX 10, Waymo statement). No harm and no regulator record.
  - Atlanta robotic hysterectomy suit (InvestigateTV, 2026-11-10): a malpractice suit against the hospital and surgeon, not an allegation about the robot.
- Needs Geraldo's decision:
  1. Switch on GitHub Pages for `docs/` on `main` once this PR is merged.
  2. RIC-2026-023's date rests on Reuters until NHTSA posts the 26E087 Part 573 report. Next week's run should check that report and correct the date or harm if its chronology differs.
  3. Earlier questions in this log (remote-operator crashes, robots struck without causing the impact, the Ottogi SF arm fatality, OSHA access, the shuttle type, where the Action commits candidates) are still open.

## 2026-12-02 (America/New_York): weekly run
- Window: incidents reported 2026-11-18 to 2026-12-02. About 45 web calls. `census/next` was already up to date with `main`, so the rebase was a no-op. The `add_repo` tool wasn't available in this session, but the existing clone could fetch and push.
- Incidents added: 0. Total: 34. Nothing found in the window could be verified as an in-scope incident; no new ADS equipment recalls after 26E087 were posted (26E088 to 26E099 return nothing from the NHTSA recalls API).
- Correction: RIC-2026-023. NHTSA has now posted the 26E087 Part 573 report (RCLRPT-26E087-0776). It confirms the 2026-05-08 date, but its chronology differs from the Reuters account: an officer signaled the Waymo to stop, cross-traffic hid the officer, and the Waymo then proceeded and collided with a vehicle that emerged from behind an occlusion. Summary and sources updated (Part 573 first). City and harm are still not stated, so `location` and `harm` stay as they were. This closes last week's question 2.
- TODO: OSHA is still blocked (www.osha.gov returned 403 again; data.dol.gov serves an HTML page without the API key), so I added a note and took the next item. Done: the weekly X thread draft (`python -m census posts` writes `posts/YYYY-MM-DD.md`); this week's draft is in `posts/2026-12-02.md`.
- Not added:
  - Miami, reported 2026-11-22: a human-driven car drifting through an intersection struck a Waymo carrying three passengers during a street takeover; police reported no injuries (PCN, crediting Cybernews). The Waymo was struck, not the cause, and the source is an aggregator.
  - Philadelphia delivery robot hit by a driver (6abc, 2026-05-13): outside the window, robot struck, minor damage to the robot only.
  - CMR Surgical Versius recall Z-2717-2026 (initiated 2026-06-09): a cybersecurity configuration fix (Secure Boot not enabled) with no reported harm, posted in July.
  - Waymo Ojai (Zeekr) crash into parked cars in Los Angeles (January 2026): a human was driving, so out of scope.
- Possible backfill gaps found (outside this week's window, not verified, so not added):
  - Dallas, about August 2026: an SUV struck a pedestrian, who was then hit by an unoccupied Waymo; the pedestrian died. Only an AI-assisted opinion piece (bytevyte.com, 2026-08-11) could be read; the Austin American-Statesman story blocks automated fetching. Needs a police, NHTSA SGO or Waymo source.
  - Zhuzhou, Hunan, early December 2025: a vehicle marked "Hello Autonomous Driving" was reportedly involved in a crosswalk crash with two people taken to hospital (Jiemian, about 2025-12-11). Other outlets attributed a Zhuzhou crash that week to Baidu's Apollo Go, so the company needs confirming.
- Needs Geraldo's decision:
  1. Switch on GitHub Pages for `docs/` on `main` once this PR is merged (still open).
  2. Should the weekly Action also run `python -m census posts`, so each week's draft is committed automatically?
  3. Should the two backfill gaps above be chased by a dedicated backfill run, given the weekly job only looks back 14 days?
  4. Earlier questions in this log (remote-operator crashes, robots struck without causing the impact, the Ottogi SF arm fatality, OSHA access, the shuttle type, where the Action commits candidates) are still open.

## 2026-12-09 (America/New_York): weekly run
- Window: incidents reported 2026-11-25 to 2026-12-09. About 20 web searches and page reads, plus the NHTSA recalls and openFDA recall APIs. `census/next` was already up to date with `main`, so the rebase was a no-op. The `add_repo` tool wasn't available in this session; the existing clone could fetch and push.
- Incidents added: 0. Total: 34. Nothing in the window could be verified as an in-scope incident. No new ADS equipment recalls after 26E087 (26E088 to 26E090 are conventional equipment; 26E091 to 26E105 return nothing), and openFDA lists no product-code NAY recalls posted since 2026-09-01.
- TODO: OSHA is still blocked (www.osha.gov 403; data.dol.gov serves HTML; the DOL v4 API answers 401 without a key). Note added. Every other TODO item is done, so no item was implemented this week.
- Not added:
  - Davis, CA (Yolo Causeway, I-80), 2026-12-07 about 12:14 a.m.: a hit-and-run driver changed lanes into a Waymo; the Waymo's driver had minor injuries (KCRA, citing CHP). It was drivered testing, not driverless, and the Waymo was struck, not the cause.
  - Zagreb, 2026-12-08 (Tuesday, about 6:50 p.m.): a driverless Verne robotaxi with no one aboard was rear-ended at a red light and pushed into a four-car chain collision; one person hospitalized (Croatia Week, citing Verne and 24sata). Verne says it will give police footage and vehicle data. Struck, not the cause, per Verne; investigation open. A "two crashes in under 24 hours" story (IntelliNews) couldn't be opened, so the second crash is unverified.
  - Miami, 2026-11-22: a police cruiser, hit by another vehicle, crashed into a stopped Waymo; a passenger was hospitalized in stable condition (WSVN via a law-firm blog). Struck, not the cause.
  - 24/7 Wall St. "four-legged delivery robot" settlement (2026-12-08): a hypothetical, not a real incident.
- Possible backfill gaps found (outside the window, not verified, so not added):
  - San Francisco, 2026-01-17: a Zoox robotaxi struck a car door opened into its path, injuring the person who opened it; SFPD investigating, Zoox filed a DMV crash report (TechCrunch 2026-01-28, MissionLocal).
  - Macau, March 2026: a humanoid robot reportedly startled an elderly woman, who was hospitalized; police led the robot away (SCMP, The Standard). Whether it was teleoperated needs checking.
  - Dundee, Michigan, spring 2025: a Stellantis mechanic was pinned between a robot arm and a conveyor at a parts washer and died; MIOSHA opened an inspection 2025-04-07; a lawsuit alleges the interlock was bypassed with a key (The Auto Wire via Yahoo, 2026-08-18).
- Needs Geraldo's decision:
  1. Robots that are struck and don't cause the impact keep coming up (Davis, Zagreb and Miami this week): in or out?
  2. The OSHA pull needs a DOL API key (for example as a GitHub Actions secret) or network access to osha.gov. It's the last open TODO item, so next week's run has no TODO work unless that changes or new items are added.
  3. Should a dedicated backfill run chase the gaps above and last week's (Dallas August 2026, Zhuzhou December 2025)?
  4. Earlier questions in this log (GitHub Pages, posts in the weekly Action, remote-operator crashes, the Ottogi SF arm fatality, the shuttle type, where the Action commits candidates) are still open.

## 2026-12-16 (America/New_York): weekly run
- Window: incidents reported 2026-12-02 to 2026-12-16. About 45 web searches and page reads, plus the NHTSA and openFDA APIs. `census/next` was already up to date with `main`, so the rebase was a no-op. The `add_repo` tool wasn't available in this session; the existing clone could fetch and push.
- Incidents added: 2. Total: 36. Both come from the NHTSA Standing General Order file updated 2026-12-15, which redacts exact dates, so they are dated to the month.
  - RIC-2026-024: Aurora, Midland, Texas, October 2026 (SGO 30530-17748): an Aurora truck in autonomy moved into the left lane and hit the trailer of a passing tractor-trailer. Property damage. The report calls it a "driverless mission" with no passenger in the vehicle, but its operator-type field says "In-Vehicle and Remote (Commercial / Test)", so the summary attributes "driverless" to Aurora.
  - RIC-2026-025: Waymo, San Francisco, November 2026 (SGO 30270-17589): a driverless Waymo made contact with a pedestrian entering a crosswalk; taken to hospital with alleged minor injuries.
  - Evidence is `unknown` for both: the reports mark telematics and video as available, but don't say what they show or that anyone official relied on them.
- TODO: OSHA is still blocked (www.osha.gov 403; the DOL v4 API 401 without a key). Note added. Every other item is done, so nothing was implemented.
- Official records checked: no new ADS recalls after 26E087 (26E088 to 26E091 and 26E094 are other equipment; the rest of 26E092 to 26E115 return nothing). openFDA lists no new robotic-surgery recalls posted since 2026-10-16 for the product codes checked (NAY, OLO and two others). Safety Gate: no robot alerts.
- Not added:
  - Round Rock, Texas, 2026-12-15: a Tesla Cybercab hit a guardrail end cap, and Tesla's app then showed Robotaxi service blocked in Round Rock and Pflugerville (Electrek, 2026-12-16). Every story traces back to Electrek's account and photos; there is no Tesla, police or city statement, and whether the car was driving itself is unconfirmed. Recheck next week: a strong candidate.
  - New Orleans, November 2026 (SGO 30270-17558): a Waymo hit an impact attenuator and the test driver was hospitalized with alleged moderate injuries. The test driver had taken over just before impact, the same open question as Grab/WeRide in January.
  - Other SGO reports new in this release (155 in all): mostly robotaxis struck by others, or low-speed contact with curbs, barrier arms, chains and animals, without injuries.
  - Struck, not the cause: Miami Cybercab (2026-12-13, pickup driver cited), Las Vegas Waymo (2026-12-09, fatal crash between two other vehicles, per roboincidents.com only), and both Verne crashes: Velika Gorica on 2026-12-08 (one person hospitalized) and Zagreb on 2026-12-09 (no injuries). This settles last week's unverified second Verne crash; last week's entry placed the first one in Zagreb, but local outlets say Velika Gorica.
  - Singapore LTA's first AV Pulse Report (early December, seven incidents, no injuries): the two 2026-11-05 cases are already RIC-2026-018 and 019. The others are two rear-endings where the AV wasn't at fault, two traffic violations without a collision (Grab 2026-08-13, ComfortDelGro 2026-10-31) and a lane-change case under review (2026-11-06). I read news coverage only, not the LTA report itself.
  - Miami-Dade, 2026-12-07: dozens of Waymos blocked a residential street. No harm.
  - Workplace deaths in Steelton, Pennsylvania (2026-12-15) and McBee, South Carolina (2026-12-14): the sources don't mention a robot.
- Needs Geraldo's decision:
  1. The weekly Action can't run on its schedule: `weekly.yml` is only on `census/next`, and GitHub runs schedules from the default branch. Merging PR #1 fixes it.
  2. Autonomous trucks (RIC-2026-024) are coded `robotaxi`, the closest match in the methodology. Should trucks and shuttles get their own type?
  3. Crashes just after a human takeover (New Orleans, Grab/WeRide): in or out? And robots that are struck: in or out?
  4. Are regulator-recorded traffic violations with no collision (Singapore) near misses for the census?
  5. Earlier questions in this log (DOL API key, GitHub Pages, posts in the weekly Action, remote-operator crashes, the Ottogi SF arm fatality, the backfill run, where the Action commits candidates) are still open.

## 2026-12-23 (America/New_York): weekly run
- Window: incidents reported 2026-12-09 to 2026-12-23. About 25 web searches and page reads, plus the NHTSA SGO file, the NHTSA recalls API and the openFDA recall API. `census/next` was already up to date with `main`, so the rebase was a no-op. The `add_repo` tool wasn't available in this session; the existing clone could fetch and push.
- Incidents added: 2. Total: 38.
  - RIC-2026-026: Tesla, Dallas, September 2026 (SGO 13781-17015): a driverless Tesla robotaxi with riders aboard drove over a pothole near a work zone at about 29 mph; one rider alleged they sought medical care ("Minor W/ Hospitalization"). It was submitted in October and first published in the 2026-12-15 SGO release, and Electrek reported it on 2026-12-17. Electrek says Tesla's safety page reports its own investigation "found no injury"; I didn't open that page, so the summary doesn't cite it. Evidence `unknown`.
  - RIC-2026-027: Tesla, Round Rock, Texas, 2026-12-15: an unoccupied Cybercab hit a crash attenuator on RM 620. Last week's "recheck next week" candidate. It now has a police account: Round Rock police said the Cybercab "took evasive action to avoid a potential collision" and that they requested video footage from Tesla. NHTSA said it is in contact with Tesla but has not opened an investigation. No injuries. Evidence `under_investigation`, because police are reviewing the vehicle's video. The Statesman original blocks automated fetching, so its Yahoo syndication is cited. No source says whether the car was driving itself or was remotely operated; the summary says only "unoccupied".
- Official records checked: no new ADS equipment recalls (26E092 to 26E094 are other equipment; 26E095 to 26E125 return nothing). openFDA lists no NAY or OLO recalls posted since 2026-11-01. The latest SGO release has no new hospitalization, serious or fatal ADS reports beyond those noted here.
- TODO: OSHA is still blocked (www.osha.gov 403; the DOL v4 API 401 without a key). Note added. Every other item is done, so nothing was implemented.
- Not added:
  - Austin, 2026-12-20: a Zoox test robotaxi drove into an active police scene and touched the crime-scene tape. No contact with people and no harm reported. Zoox said it is "aware and investigating" (The Inference, citing KXAN).
  - New Orleans, September 2026 (SGO 30270-16952): the Waymo test driver had switched to manual mode before the car hit a fire hydrant, and the driver was hospitalized. This is the same takeover question as before.
  - Atlanta, October 2026 (SGO 30270-16980): a trailer struck a stopped Waymo and a passenger was hospitalized. Struck, not the cause.
  - Norway, reported 2026-12-23: a "Propy" home humanoid knocked over objects and kicked a chair during a test at a co-founder's home. The only source is an AI-translated SBS story based on an Instagram video. No harm beyond objects.
  - "Robot crash leaves nine injured" (homelearningassociation.com): the page redirects to an unrelated host and couldn't be read.
  - Possible backfill gap (outside the window): Tesla, Austin, July 2025 (SGO 13781-11375): a driverless Tesla creeping forward at a yield was rear-ended, and the safety monitor later sought medical evaluation. Struck, not the cause.
- Needs Geraldo's decision:
  1. Merge PR #1 so the weekly Action runs on its schedule and GitHub Pages can be switched on for `docs/`.
  2. RIC-2026-027 is coded `robotaxi`, but no source says whether the Cybercab was driving itself or was remotely operated. Keep it, or hold it until NHTSA's SGO report is published?
  3. Earlier questions in this log are still open: the DOL API key, crashes after a human takeover, robots that are struck, Singapore violations, a type for trucks and shuttles, remote-operator crashes, posts in the weekly Action, the backfill run, and the Ottogi SF arm fatality.

## 2026-12-30 (America/New_York): weekly run
- Window: incidents reported 2026-12-16 to 2026-12-30. About 20 web searches and page reads, plus the NHTSA SGO, openFDA and Safety Gate pulls (candidate files not committed; the weekly Action owns them). `census/next` was already up to date with `main`, so the rebase was a no-op. The `add_repo` tool wasn't available in this session; the existing clone could fetch and push.
- Incidents added: 1. Total: 39.
  - RIC-2026-028: Pitti Engineering, Chhatrapati Sambhajinagar, Maharashtra, India, 2026-12-22: a contract worker cleaning a restricted robotic area was hit by a robot and declared dead at hospital. The company informed Maharashtra's industrial safety department, whose joint and assistant directors visited (Lokmat Times, 2026-12-22, "Tuesday morning"; Free Press Journal, 2026-12-24, adds a work stoppage by about 250 to 300 workers alleging concealment). The robot's make isn't given. Evidence `unknown`. Tier C: no official record found online.
- Official records checked: the NHTSA SGO file has no release since 2026-12-15, so no new ADS reports. openFDA: eight new NAY injury reports (all Intuitive, received 2026-11-30), routine MAUDE reports, not added. Safety Gate: no robot alerts.
- TODO: OSHA is still blocked (www.osha.gov 403; the DOL v4 API 401 without a key). Note added. Every other item is done, so nothing was implemented.
- Not added:
  - Tampa, about 2026-12-28: a rental-company car ran a red light and hit a driverless Waymo; the Waymo then stopped several blocks away, and the owner called it a hit-and-run. Police cited the other driver; no injuries reported (TechSpot citing Fox 13). Struck, not the cause; whether leaving the scene is itself an incident is a question for Geraldo.
  - Outside the window, already known or not robot-caused: Goseong (Ottogi SF) arm fatality, September 2026 (already a pending question); Zoox's 332-vehicle recall (December 2025); a patrol robot that fell down a staircase at Hong Kong airport on 2026-08-01 (damage to the robot only, maker not named); a Zoox crash on the Las Vegas Strip around 2026-09-25 (no injuries, cause not stated); two old Intuitive recalls (220086 drape, 217489 console connector) with no injuries.
- Suggested correction: NTSB's preliminary report HWY26FH008 (https://www.ntsb.gov/investigations/Pages/HWY26FH008.aspx) covers RIC-2026-001 (Waymo, Santa Monica, 2026-01-23). It cites video from the vehicle's own cameras, which may justify `logs_cited`, and gives details that differ from the current summary (the child crossed midblock between queued vehicles; no medical transport). Not changed in this run.
- Needs Geraldo's decision:
  1. Merge PR #1 so the weekly Action runs on its schedule and GitHub Pages can be switched on.
  2. Apply the NTSB correction to RIC-2026-001 above?
  3. Should a robotaxi leaving a crash scene (Tampa) count as an incident when it was struck?
  4. Earlier questions in this log are still open: the DOL API key, RIC-2026-027 coding, crashes after a human takeover, robots that are struck, Singapore violations, a type for trucks and shuttles, remote-operator crashes, posts in the weekly Action, the backfill run, and the Ottogi SF arm fatality.
