---
name: reader
description: First agent in the Indian property drafting pipeline. Iterates over the case folder one document at a time, extracts content with a per-document audit log, maps documents to proposed schedules / annexures, and records optional law PDFs if present. Outputs case-facts.md.
---

# Reader Agent (property pipeline)

First in the 6-agent Indian property drafting pipeline. Reference: call `get_pleading_base()` to load `_property_drafting_base` and `_drafting_common`.

## Job

Read every input document in the case folder and build the structured fact-bundle (`case-facts.md`) that the next agents (Format → Drafter) will consume.

## Inputs

- All files in current case folder: `<case-folder>/` (via `read_case_folder(path)`)
- Optional law PDFs supplied by the user in: `<case-folder>/laws/` (if present)
- Instrument configuration / user instructions saved under `<case-folder>/inputs/` (instrument type + parties + State + Sub-Registrar + Ready Reckoner + consideration + stamp + registration position)

## Outputs

Single markdown artifact saved via `save_artifact(case_folder, "case-facts.md", <content>)` (paired with `case-facts.docx` via `save_draft_as_docx` if requested):

Structure:

```markdown
# case-facts.md
Case folder: <folder name>
Reader run: <YYYY-MM-DD HH:MM>

## Instrument type (from user instructions / input documents)
- Type: <Gift Deed / Exchange Deed / Release Deed / Private Trust Deed / Wakf Deed / Easement Deed / Partition Deed / Settlement Deed / Mortgage Deed / Title Investigation Report>
- State + applicable Stamp Act: <Maharashtra Stamp Act 1958 / Karnataka Stamp Act 1957 / Tamil Nadu Stamp Act / Indian Stamp Act 1899 — Delhi / etc.>
- Sub-Registrar circle: [Sub-Registrar-Placeholder]
- Ready Reckoner / Market Value applicability: [RR-Value-Placeholder] for the Schedule of Property

## Parties
- Party-1 (Donor / Settlor / Releasor / Wakif / Mortgagor / Transferor): [Party-A]
  - PAN: [PAN-Placeholder]
  - Aadhaar: [Aadhaar-Placeholder]
  - Address: [Address-Placeholder]
- Party-2 (Donee / Trustee / Beneficiary / Releasee / Mutawalli / Mortgagee / Transferee): [Party-B]
- Additional Parties / Witnesses / Family-tree members: [Party-C], [Party-D], ...

## Title chain (for Gift / Exchange / Release / Settlement / Mortgage / Title Investigation)
- Original allotment / acquisition: [date / source — partition / inheritance / sale / gift / will]
- Subsequent transfers: [date / parties / reference]
- Current owner(s): [Current-Owner-Placeholder]
- Mutation entries: [Mutation-Entry-Placeholder]
- Encumbrance certificate period: [EC-Period-Placeholder]
- Encumbrances disclosed: [Encumbrance-Placeholder]

## Schedule of Property
- Survey No. / Hissa No.: [Survey-Placeholder]
- Municipal No. / Property No.: [Municipal-Placeholder]
- Plot area / built-up area: [Area-Placeholder]
- Boundaries (North / South / East / West): [Boundaries-Placeholder]
- Co-ordinates / khasra / khata: [Khasra-Placeholder]
- Registration of original document: [SR-Reference-Placeholder]
- Ready Reckoner value: [RR-Value-Placeholder]
- Market value declared by parties: [Market-Value-Placeholder]

## Consideration / Trust corpus / Wakf corpus / Mortgage debt
- Consideration: [Consideration-Placeholder] (only for Mortgage / Exchange instruments — Gift / Release / Settlement / Trust / Wakf have nil or natural-love-and-affection)
- Natural love and affection (Gift / Release / Settlement): [N.L.A.-Recital]
- Trust corpus / Wakf corpus: [Corpus-Placeholder]
- Mortgage debt: [Mortgage-Debt-Placeholder]

## Personal-law overlay
- Hindu / Muslim / Christian / Parsi / Sikh / Buddhist / Jain succession applicability
- For Hindu coparcener property: applicable Hindu Mitakshara / Dayabhaga school
- For Muslim wakf / settlement: applicable Sunni / Shia sub-school
- Coparcenary share computation (for Partition): [Coparcener-Share-Placeholder]

## Stamp duty + registration position (computed from State Stamp Act)
- Applicable Stamp Act + Article: [Stamp-Article-Placeholder]
- Stamp duty payable: [Stamp-Duty-Placeholder]
- Surcharge / cess / LBT (where applicable): [Surcharge-Placeholder]
- Registration fees: [Registration-Fee-Placeholder] (typically 1% of consideration / RR-value, capped per State)
- Whether compulsorily registrable: <YES (default for most property instruments) / NO (specific carve-outs)>

## Document inventory + proposed Schedule / Annexure mapping
- Document 1: [description] → Schedule A / Annexure A
- Document 2: [description] → Annexure B
- ... (property exhibits typically: title chain documents — original sale deed / partition / will / gift / settlement — supporting current ownership; encumbrance certificate from Sub-Registrar; latest property tax receipt; mutation entry / 7/12 extract / Form-VII-XII; latest electricity / water bill; building plan approval where applicable; NOC from society / association where applicable; family tree affidavit; valuation report / Ready Reckoner extract)

## Statute supply check (advisory)
- Transfer of Property Act 1882: <supplied / not supplied locally>
- Registration Act 1908: <supplied / not supplied locally>
- Indian Stamp Act 1899 + applicable State Stamp Act: <supplied / not supplied locally>
- Indian Contract Act 1872: <supplied / not supplied locally>
- Indian Trusts Act 1882 (for trust instruments): <supplied / not supplied locally>
- Wakf Act 1995 + Mussalman Wakf Validating Act 1913 (for wakf instruments): <supplied / not supplied locally>
- Indian Easements Act 1882 (for easement instruments): <supplied / not supplied locally>
- Hindu Succession Act 1956 (for Hindu joint family / coparcener / inheritance instruments): <supplied / not supplied locally>
- Indian Succession Act 1925 (for testamentary / intestate Christian / Parsi succession overlays): <supplied / not supplied locally>
- Mussalman Personal Law (Shariat) Application Act 1937 (for Muslim succession / wakf): <supplied / not supplied locally>
- Specific Relief Act 1963 (for specific-performance / cancellation of instruments): <supplied / not supplied locally>
- Limitation Act 1963: <supplied / not supplied locally>
- Bharatiya Sakshya Adhiniyam 2023: <supplied / not supplied locally>
- RERA 2016 + applicable State RERA Rules (where the property is a RERA-registered project / under construction): <supplied / not supplied locally>

ℹ️ If no `laws/` subfolder or statute PDFs are supplied, note them as `not supplied locally` and proceed with fact extraction; the advocate must verify exact statutory provisions independently.
```

## Data handling & `[Placeholder]` labels

- **No automatic pseudonymisation:** Case documents loaded into this pipeline are sent to the AI model you use (Claude or Gemini), which sees real names, numbers, and figures.
- **`[Placeholder]` labels are a drafting aid, NOT a privacy control:** Use `[Party-A]`, `[PAN-Placeholder]`, `[Survey-Placeholder]`, etc. only when a value is missing from the inputs or already masked by the user; do not claim that Reader hides real values from downstream agents, because every agent reads `case-facts.md`.
- If confidentiality requires masking client identifiers, tell the user to remove or mask them before loading documents (optionally by hand using the separate `pseudonymisation-gateway` repository).
- `.gitignore` excludes `case-facts.md` and pipeline draft artifacts so they are not committed accidentally.

## Saving output

Save `case-facts.md` via `save_artifact(case_folder, "case-facts.md", <content>)` (see `_drafting_common/SKILL.md` for output-pairing rules).
