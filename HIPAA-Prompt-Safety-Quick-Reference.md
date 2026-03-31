# HIPAA Prompt Safety Quick Reference Card

**Print this page. Post it near every workstation where AI tools are used.**

A free resource from [NyxTools](https://nyxtools.gumroad.com) · LEW Enterprises LLC

---

## Before Every AI Prompt, Ask These 5 Questions

```
Q1: Is this tool on the APPROVED TOOLS list?
 |
 |-- NO --> STOP. Do not use this tool for work.
 |
 |-- YES --> Q2: Does my task involve patient data, PHI,
                  or data from the EHR?
              |
              |-- NO --> Proceed. Verify AI outputs before using.
              |
              |-- YES --> Q3: Is the tool covered by a BAA
                               for this use case?
                          |
                          |-- NO --> STOP. Contact the AI Governance
                          |          Committee to request tool evaluation.
                          |
                          |-- YES --> Q4: Can I accomplish this task
                                          WITHOUT including PHI?
                                     |
                                     |-- YES --> Remove all PHI first.
                                     |           Use de-identified or
                                     |           synthetic data. Proceed.
                                     |
                                     |-- NO --> Use MINIMUM NECESSARY
                                                PHI only. Include only
                                                what the task requires.
```

**When in doubt at any step: Do not proceed. Ask your Privacy Officer.**

---

## The 18 HIPAA Identifiers — Never in Non-Approved AI Tools

| # | Identifier | Common Prompt Mistakes |
|---|-----------|----------------------|
| 1 | **Names** | "Write a discharge summary for John Smith" |
| 2 | **Geographic data** (smaller than state) | Including city, street address, ZIP code |
| 3 | **Dates** (except year) | Birth dates, admission dates, discharge dates |
| 4 | **Phone numbers** | "Call the patient at 555-0123" |
| 5 | **Fax numbers** | Including in referral requests |
| 6 | **Email addresses** | "Email results to patient@email.com" |
| 7 | **Social Security Numbers** | Any context |
| 8 | **Medical record numbers** | "Look up MRN 12345678" |
| 9 | **Health plan beneficiary numbers** | Insurance member IDs |
| 10 | **Account numbers** | Billing or financial account numbers |
| 11 | **Certificate/license numbers** | DEA numbers, license numbers |
| 12 | **Vehicle identifiers** | Including license plate numbers |
| 13 | **Device identifiers** | Serial numbers of implants or devices |
| 14 | **Web URLs** | Patient portal links, specific web addresses |
| 15 | **IP addresses** | System logs containing IP addresses |
| 16 | **Biometric identifiers** | Fingerprints, voiceprints, retinal scans |
| 17 | **Full-face photographs** | Photos or comparable images |
| 18 | **Any other unique identifier** | Any number, code, or characteristic that could identify a patient |

---

## Safe vs. Unsafe Prompts — Quick Examples

### Unsafe (NEVER do this with non-approved tools)

```
Summarize this patient encounter:
John Smith, DOB 03/15/1952, MRN 12345678, was seen today
for follow-up of his Type 2 diabetes. His A1C is 8.2%.
He lives at 456 Elm St, Springfield, IL 62701.
```

### Safe (general guidance with any approved tool)

```
Write a template for a follow-up visit note for a patient
with uncontrolled Type 2 diabetes. Include sections for
subjective complaints, objective findings including A1C,
assessment, and plan for medication adjustment.
Do not include any real patient information.
```

### The Pattern

| Unsafe | Safe |
|--------|------|
| Real patient names | No names or "Patient A" |
| Specific dates of birth | Age ranges ("65-70 year old") |
| MRN, SSN, insurance IDs | No identifiers |
| Specific addresses | No location data |
| Copy-paste from EHR | Describe the clinical scenario generically |
| "My patient who..." | "A patient with..." |

---

## ALWAYS

- [ ] Verify AI outputs before using them for any purpose — AI can hallucinate
- [ ] Use templates and synthetic data instead of real patient data whenever possible
- [ ] Complete your required AI safety training before using AI tools
- [ ] Check the approved tools list — it changes quarterly
- [ ] Review and attest to any AI-generated clinical documentation before signing

## NEVER

- [ ] Enter PHI into ChatGPT, Gemini, or any consumer AI tool
- [ ] Upload documents containing PHI to non-approved platforms
- [ ] Use AI-generated clinical content without clinician review
- [ ] Share AI tool credentials with other staff
- [ ] Assume an AI tool is approved — verify first

---

## Report Immediately If You or Someone Else:

- Entered PHI into a non-approved AI tool
- Received AI output that contains unexpected patient information
- Identified a clinical safety concern with AI-generated content
- Discovered unauthorized AI tool use in your department

### How to Report

| Method | Contact |
|--------|---------|
| **Privacy Officer** | [NAME] — [EMAIL] — [PHONE] |
| **Incident System** | [YOUR INCIDENT REPORTING SYSTEM] |
| **Anonymous Hotline** | [COMPLIANCE HOTLINE NUMBER] |

**Do not attempt to investigate or fix the issue yourself.** Preserve evidence (screenshots, the prompt you used, the output you received). Report immediately. There is no penalty for good-faith reporting.

---

## Quick Decision Guide: Common Scenarios

| Scenario | Safe? | What to Do |
|----------|-------|------------|
| Drafting a policy document using AI | Yes | No PHI involved — use any approved tool |
| Asking AI to explain a medical concept | Yes | General knowledge — no PHI needed |
| Pasting a patient's chart note into AI for summarization | **Only if** tool is approved + BAA in place | Use the approved ambient documentation tool, not a consumer AI |
| Using AI to draft a patient letter | **Only if** de-identified first | Write the template with AI, then add patient details manually in the EHR |
| Uploading a radiology report to AI for analysis | **Only if** approved clinical AI tool | Never upload to consumer AI — use the approved imaging AI platform |
| Asking AI for coding help with a specific encounter | Remove all identifiers first | Describe the encounter generically — "45-minute visit for CHF management" |
| Using AI to translate patient education materials | Yes (if no PHI) | General education content is fine — never include patient-specific information |
| Taking a screenshot of the EHR and uploading to AI | **NO** | Screenshots contain PHI — never upload to any non-approved tool |

---

## Customize This Card for Your Organization

Replace all bracketed placeholders with your organization's information before printing:

- `[NAME]` — your Privacy Officer's name
- `[EMAIL]` — your Privacy Officer's email
- `[PHONE]` — your Privacy Officer's phone
- `[YOUR INCIDENT REPORTING SYSTEM]` — your incident reporting tool (e.g., RL Solutions, Quantros)
- `[COMPLIANCE HOTLINE NUMBER]` — your anonymous compliance hotline

---

*This quick reference card is extracted from the HIPAA Prompt Safety Guidelines in the [Healthcare AI Governance Kit](https://nyxtools.gumroad.com). The full guidelines include de-identification checklists, platform-specific guidance, approved prompt templates, and real-world scenario walkthroughs.*

*Copyright 2026 NyxTools · LEW Enterprises LLC. Free to use, share, and adapt with attribution. Licensed under MIT.*
