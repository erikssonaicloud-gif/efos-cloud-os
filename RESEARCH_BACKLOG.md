# RESEARCH_BACKLOG.md — Open Evidence Gaps and Next Actions
# Updated 2026-12-17 · Sync branch: sync/accountability-research-v2

## Purpose

This backlog registers every source-registration gap, unverified assertion, and pending research question identified during the 2026-12-17 accountability research synchronization. Per the START_HERE.md directives: "If source unavailable, leave a clearly marked backlog entry rather than blocking all other verified changes" and "Never commit a claim solely because it occurs repeatedly in derivative files."

---

## Evidence Gaps — Registration Required

### EG-001: Norby opinion — source registration pending

- **Item:** Judge Susie Norby's December 29, 2017 letter opinion (17CV25621) reversing $71,400 municipal judgment
- **What we have:** Summary in comparative-institutional-histories.html; references to analysis and disposition
- **What is missing:** SHA-256 hash of the original PDF; formal judgment; remand disposition; full text extraction
- **Source locator (internal):** https://drive.google.com/file/d/19LC1pbWwlxMHv7UDlQGy67g4ZmvW8xXL/view
- **Next action:** Download original PDF, compute SHA-256, store in Evidence_Vault, extract full text
- **Evidence class currently:** A-V (summary from inspected opinion)
- **Evidence class after registration:** A-V (full text with hash)
- **Blocking what:** Publication of Norby as a fully verified successful-review comparator

### EG-002: Matheson 17CV43937 — final disposition and CERT role

- **Item:** Final foreclosure disposition, CERT role, and any remand outcome for the Matheson matter
- **What we have:** Caption (Anna Marie Matheson, Mark Matheson, Wells Fargo, unknown parties); Nov 19 2018 answer; Apr 3 2019 Myers declaration (C-BASS 2006-SC1)
- **What is missing:** Final judgment, sale records, CERT registration, any appeal
- **Source locator (internal):** Foreclosure compilation first volume — https://drive.google.com/file/d/10tOykPTGR5Pt8jVuSQ9Y3IXa81fBxkda/view
- **Next action:** Retrieve foreclosure register and final disposition; verify CERT association
- **Evidence class currently:** A-V (caption, answer, declaration)
- **Evidence class after registration:** A-V (full docket)
- **Blocking what:** Complete Matheson comparator entry; CERT chronology

### EG-003: Wetzel opinion — text extraction unsuccessful

- **Item:** Wetzel opinion referenced in the Matheson matter; text extraction previously failed
- **Source locator (internal):** https://drive.google.com/file/d/1acogQaoRyQ5iiq_m06v0p8a81AJ-ouQ_/view
- **Next action:** Re-attempt extraction using OCR layer or alternate PDF reader; register hash
- **Evidence class currently:** C (unverified reference)
- **Evidence class after registration:** A-V
- **Blocking what:** Complete Matheson legal analysis

### EG-004: Later PurpleAir AQI report — primary source registration

- **Item:** `FINAL_AQI_FINDINGS.md` and `oregon_city_audit_report_purpleair.md` (15 histories, 1,931 hourly observations, 12 usable focal series, closest sensor CNL-PA1 2.78 km, peak reconstructed AQI 108)
- **What we have:** Prior-inspection summary in the handoff; link to Julius session
- **What is missing:** Original report file, SHA-256 hash, computational scripts, exact time windows and methods
- **Source locator (internal):** Julius session https://julius.ai/chat?id=8bcefd5b-51fb-42d5-9de9-966f1a859cac ; derived folder `conv_8bcefd5b-51fb-42d5-9de9-966f1a859cac/final_aqi/`
- **Next action:** Retrieve original report; register hash; verify accessibility of Julius session
- **Evidence class currently:** C (prior-inspection summary)
- **Evidence class after registration:** A-R (reconstructed from primary sensor data)
- **Blocking what:** Promotion of AQI findings from C to A-R; superseding CAMS comparison without overwriting

### EG-005: Stormwater model computational artifacts

- **Item:** Scripts and register linkage for Chapin/Bluff stormwater terrain analysis (87 vs 2,095 ft³; 0.40 vs 1.61 ft depths)
- **What we have:** `Chapin_Bluff_Stormwater_Report.md` (original recovered report, current Library version)
- **What is missing:** Computational scripts, input LiDAR data, register linkage, model version
- **Source locator (internal):** https://chatgpt.com/library/share/libfile_20cf2518ac508191842048927773612f?account_id=personal
- **Next action:** Retrieve computational artifacts; register hash; document model version and parameters
- **Evidence class currently:** A-R (source-linked reconstruction)
- **Evidence class after registration:** A-R (full artifact set)
- **Blocking what:** Publication-ready stormwater findings; elevation to billing-relevant evidence (currently Category 4: modeled surface routing only)

### EG-006: 2024 smoke-test calendar and field logs

- **Item:** Original calendar showing smoke test was scheduled since January 2024 (before first municipal trial session); field logs; subsequent results
- **What we have:** Researcher's account (advance scheduling as counter-evidence to retaliation hypothesis; no smoke observed at property; no subsequent results received)
- **What is missing:** Calendar records, field logs, notice documents, subsequent CCTV results
- **Source locator (internal):** Oregon City municipal records (to be identified)
- **Next action:** Request property-specific test logs, prior notices, subsequent CCTV, basin and eligibility records
- **Evidence class currently:** C (researcher account)
- **Evidence class after registration:** A-V
- **Blocking what:** Sewer/EMS cross-reference analysis; confirming or refuting retaliation hypothesis

### EG-007: Grant identity on Trustee Deed 2016-031273

- **Item:** Confirm whether the Chapin Court parcel was conveyed to Turning Leaf Homes, LLC or Turning Leaf Homes III, LLC
- **What we have:** Trustee Deed recorded 5/16/16 (Instrument No. 2016-031273); settlement terms ($5,000 agreement reported 1/28/16)
- **What is missing:** Direct inspection of the recorded deed text
- **Source locator:** Clackamas County Recorder (Instrument No. 2016-031273)
- **Next action:** Retrieve and inspect the recorded deed; reconcile with settlement documents
- **Evidence class currently:** A-V (recording data) + C (grantee identity)
- **Evidence class after registration:** A-V (deed text)
- **Blocking what:** Final resolution of TLH vs TLH III distinction; correction of any remaining name-inference errors

### EG-008: Myers lender-side transition date

- **Item:** Exact date of first lender-side filing by Jeffrey A. Myers (researcher reports "by late 2016")
- **What we have:** Phase 1 investor-side work 2014-2015 (Myers Pleadings Inventory E3-E18); lender-side appearances 2017-2023 (E19-E40)
- **What is missing:** Earliest signed lender-side filing; exact transition date
- **Next action:** Register earliest lender-side filing from case inventory; verify against docket
- **Evidence class currently:** C (researcher report)
- **Evidence class after registration:** A-V
- **Blocking what:** Precise timeline of representation shift; consent/disclosure analysis

### EG-009: Fitch v. Turning Leaf Homes — caption clarification

- **Item:** Distinguish Fitch (TLH v. TLH IV) from the broader Baron portfolio litigation
- **What we have:** Researcher reference; no exact filing registered
- **Next action:** Retrieve and register the Fitch filing; clarify parties and holding
- **Evidence class currently:** C
- **Blocking what:** Comparator lead completion (currently held as comparator until exact filings verified)

### EG-010: Hiday (18CV51697) — separate TLH/Fite caption verification

- **Item:** Verify parties and judgment details in The Bank of New York Mellon v. Hiday, Turning Leaf Homes, LLC, Fite, LLC, et al.
- **What we have:** Caption from docket table; Myers filed on behalf of BNYM
- **What is missing:** Full docket review; judgment details; whether TLH and Fite were properly named as separate defendants
- **Next action:** Retrieve and review full docket
- **Evidence class currently:** A-V (caption)
- **Blocking what:** Judicial estoppel analysis; confirmation that TLH and Fite were separately captioned three months after 17CV38591 hearing

### EG-011: Crimson Oxbow / Big Blue BAP source registration

- **Item:** Earlier bankruptcy-purchase work (through 2014) and reported sheriff-sale/redemption-right acquisition/waiver history
- **What we have:** Researcher reference to "reported Big Blue BAP and Crimson Oxbow sheriff-sale/redemption-right acquisition/waiver history"
- **What is missing:** Case citations, docket numbers, filing dates
- **Next action:** Register sources; verify acquisition/waiver details
- **Evidence class currently:** C
- **Blocking what:** Completion of Phase 1 representation history; distinction from Chapin matter

### EG-012: Sixth DOGAMI publication

- **Item:** Antigravity reported six local DOGAMI publications; only five identified
- **What we have:** GMS-119 (2009), O-19-09 (2019), O-24-07 (2024), O-25-07 (2025), SP-03 (1978)
- **What is missing:** Sixth publication identification
- **Next action:** Review DOGAMI catalog for Clackamas County-relevant publications; identify the sixth
- **Evidence class currently:** C
- **Blocking what:** Complete geological context inventory

### EG-013: Latvian pilot — denominator clarification

- **Item:** Three partial individualized answers and six no individualized answer located in Latvian pilot
- **What we have:** Different jurisdiction and denominator; no pooled prevalence
- **What is missing:** Full request log, response dates, completeness assessment
- **Next action:** Register the nine requests and responses; document methodology
- **Evidence class currently:** C
- **Blocking what:** Comparative legal-basin analysis (kept separate from Oregon counts)

### EG-014: Aerial canopy quantification

- **Item:** 15 distinct usable aerial years (1996-2024) identified in previously inspected Julius inventory; no quantified canopy or causal attribution
- **What we have:** Inventory of dates and sources; corrected 2014-2024 composite `chapin_2014_2024_corrected_comparison.jpg` and `chapin_property_timeline.csv`
- **What is missing:** Quantitative canopy metrics; before/after change analysis
- **Next action:** Register sources; develop bounded canopy quantification (not causal attribution)
- **Evidence class currently:** A-R (inventory) + C (no quantification)
- **Blocking what:** Canopy change analysis; supporting or refuting deforestation hypothesis

### EG-015: Landsat scene metadata

- **Item:** Native thermal resolution 60-120m by sensor; resampled to 30m; no parcel attribution; daily-high vs overpass weather provenance
- **What we have:** Existing 12/12 positive center contrasts (+7.02-17.31°F) and 3x3 mean contrasts (+7.74-16.19°F)
- **What is missing:** Per-scene metadata documentation; resampling method details
- **Next action:** Document provenance of each Landsat scene; preserve existing findings
- **Evidence class currently:** A-R
- **Blocking what:** Full reproducibility of thermal contrasts

---

## Research Leads — Competing Hypotheses (Not Findings)

### RL-001: Former-client conflict in 17CV38591

- **Status:** Competing hypotheses only
- **Hypotheses:** (a) administrative error, (b) procedural advantage, (c) relationship-obscuring motive, (d) financial incentive (particularly speculative — internal pending billing evidence)
- **Evidence for:** Prior TLH/RenX representation in separate matters; service on withdrawn counsel; MERS assignment discrepancy
- **Evidence against / limits:** No established substantial relationship, consent, or confidential information use; earlier mortgage difficulties preceded recall activity
- **Next action:** Retrieve billing records (if any); analyze actual pleadings for confidential strategy reuse

### RL-002: Retaliation hypothesis (Matheson municipal enforcement)

- **Status:** Not an adjudicated finding; Norby did not decide retaliation
- **Evidence for:** Mayoral recall banner; roof repair enforcement sequence; incorrect initial code reference; missing trial audio
- **Evidence against:** Earlier mortgage difficulties preceded recall; advance smoke-test scheduling (if verified)
- **Next action:** Verify smoke-test calendar; retrieve Norby remand outcome

### RL-003: Lien validity vs. reformation vs. name correction

- **Status:** Separate questions, not combined
- **Distinctions:** (a) custody (who holds the note/deed), (b) standing (who can enforce), (c) lien validity (OC10 vs OC11 trust mismatch), (d) name correction (TLH vs Fite LLC)
- **Note:** August 2026 reformation order is distinct from recorder implementation; unknown if implemented
- **Next action:** Register reformation order; check recorder implementation (dated search)

### EG-016: Seven-sheet workbook — candidate sharing derivative, not publication-ready

- **Item:** `foreclosure_commons/Baron_Entity_Litigation_Tracker_Master.xlsx` (7 sheets)
- **What we have:** 7-sheet derivative verified identical to the full 9-sheet source for all 7 shared sheets
- **What is missing:** Privacy redaction review; removal or redaction of case names, party names, case numbers, attorney names, and property addresses before any public release
- **Why this matters:** Removing two internal worksheets (Research Leads & Corrections, Correction Log) does NOT establish privacy. All 7 remaining sheets contain identifying information.
- **Next action:** Full redaction review before any public or deidentified publication. Until then, treat as candidate sharing derivative for invited collaborators only.
- **Classification:** `CANDIDATE_SHARING_DERIVATIVE` — NOT `APPROVED_PUBLIC` or `APPROVED_DEIDENTIFIED`

---

## Closeout Corrections — Propagated Error Search Results (2026-12-17)

A bounded search was performed across all HTML and Markdown derivatives for the following residual factual errors that survived the initial synchronization:

| Pattern searched | Files scanned | Matches found | Action taken |
|---|---|---|---|
| "helped TLH acquire" / "assisted TLH in acquiring" / "exact parcel he helped" | retrospective-justice-foreclosure-forensics.html, privity.html, privity-paradox.html, comparative-institutional-histories.html, oregon-city-accountability-research.html | 1 match (retrospective line 956, docket table 17CV38591) | CR-007 applied — corrected |
| "constitute extrinsic fraud" / "proving actual knowledge" | retrospective-justice-foreclosure-forensics.html | 2 matches (Entity Misidentification row, Hiday row) | CR-008, CR-009 applied — corrected to potential/research-lead |
| "SIDE-SWITCHING" in heading/badge | retrospective-justice-foreclosure-forensics.html | 2 matches (badge, heading) | CR-010 applied — corrected to REPRESENTATION-HISTORY REVIEW |
| "side-switching audit" in page descriptions | oregon-city-accountability-research.html | 1 match (deliv-card) | CC-001 applied — corrected to representation-history review |
| Matheson caption including TLH as defendant | retrospective-justice-foreclosure-forensics.html | 0 matches (already corrected in CR-006) | None needed |

**Binary reports (PDF, XLSX):** Inspected via text-extraction where feasible. The corrected workbook contains no text-level assertions (it is data, not narrative). The `FORMAL_REMEDIES_AND_PRACTICAL_ACCESS.pdf` is a general reference document without case-specific overstatements. The `Chapin_Bluff_Stormwater_Report.md` uses bounded language (Category 4, modeled routing only, no billing determination) consistent with the correction instructions.

**Inaccessible derivatives requiring registration:**
- `sources/Basin_Pilot_Evidence.xlsx` — held in handoff ZIP at `/tmp/handoff_1nYg/extracted/sources/`; SHA-256 verified but not independently reviewed cell-by-cell
- `sources/FORMAL REMEDIES AND PRACTICAL ACCESS.pdf` — integrated as `FORMAL_REMEDIES_AND_PRACTICAL_ACCESS.pdf`; text extraction not fully audited
- Julius.ai session reports (aerial inventory, corrected composite, PurpleAir AQI) — external URLs, not locally accessible; registered as EG-004 and EG-014
- ChatGPT shared library files (stormwater, Legal Basin validation) — external URLs, not locally accessible; registered as EG-005 and EG-006

## Publication Readiness Checklist

Before any accountability research is published:

- [ ] All EG-001 through EG-015 registrations completed (or explicitly deferred with rationale)
- [ ] All A-R evidence has source linkage and SHA-256 hashes
- [ ] All C-class claims either promoted or removed from public-facing pages
- [ ] Norby opinion registered and full text extracted
- [ ] Matheson docket fully reviewed
- [ ] Grantee identity on Trustee Deed confirmed
- [ ] Environmental baselines documented with provenance
- [ ] Access control decision made (Vercel Basic Auth or content removal from public repo)
- [ ] Review by Anni before any merge/deployment
