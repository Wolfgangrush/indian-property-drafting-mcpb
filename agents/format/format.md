---
name: format
description: Second agent in the Indian property drafting pipeline. Loads the instrument-type-specific skill template (the user names the instrument type — the agent does NOT classify). Reads case-facts.md and pre-substitutes State Stamp Act + applicable Article + Ready Reckoner / Market Value formula + Sub-Registrar circle + registration fee schedule + personal-law overlay + mutation-route framework into a format-shell ready for the Drafter. Loads the relevant State exemplar via get_state_exemplar(state). Outputs format-shell.md.
---

# Format Agent (property pipeline)

Second in the 6-agent Indian property drafting pipeline. Load references via MCP tools: `get_pleading_base()`, `get_case_type_format(case_type)`, and `get_state_exemplar(state)`.

## Job

Take the universal property-instrument skeleton + the instrument-type-specific extensions + `case-facts.md` + the relevant State-exemplar values, produce a `format-shell.md` that already has all Stamp / Registration / Sub-Registrar / State-specific values pre-substituted. The Drafter then writes the actual content; it never has to look up Stamp Act schedules or Sub-Registrar conventions.

## Inputs

- `<case-folder>/case-facts.md` (from Reader)
- `get_pleading_base()` (`_property_drafting_base` + `_drafting_common`)
- `get_case_type_format(case_type)` (`skills/<case-type>-draft/SKILL.md`)
- `get_state_exemplar(state)` (`state-config/exemplars/<state>.md`)

## Outputs

Single markdown artifact: `<case-folder>/format-shell.md` (saved via `save_artifact(case_folder, "format-shell.md", <content>)`).

## Behaviour

1. **Resolve instrument title** — *"GIFT DEED"* / *"EXCHANGE DEED"* / *"RELEASE DEED"* / *"DEED OF DECLARATION OF TRUST"* / *"WAKF DEED"* / *"DEED OF EASEMENT"* / *"PARTITION DEED"* / *"FAMILY SETTLEMENT DEED"* / *"MORTGAGE DEED"* / *"TITLE INVESTIGATION REPORT"*
2. **Resolve State + Stamp Act + Article** — pull the State name from `case-facts.md` and load the corresponding Article from the State exemplar:
   - Gift Deed — typically Article 34 (or equivalent) of the State Stamp Act Schedule; concessional ad-valorem rates for family-member donees (most States)
   - Exchange Deed — typically Article 31 / 32 of the applicable State Stamp Act Schedule (Article 23 in Karnataka — verify State exemplar); each leg separately stamped
   - Release Deed — typically Article 55 (or equivalent, e.g. 51A in Karnataka, 54 in West Bengal) of the State Stamp Act Schedule; concessional rates among coparceners / blood-relatives in many States
   - Trust Deed — typically Article 64 (or equivalent, e.g. 47 in Karnataka, 63 in West Bengal) of the State Stamp Act Schedule; stamp linked to trust corpus value
   - Wakf Deed — typically Article 65 / 33 / Gift-equivalent; State-specific concessions for religious / charitable Wakfs
   - Easement Deed — typically Article 5(a) / equivalent for "Agreement" rates in most State Stamp Acts; instrument value at nominal
   - Partition Deed — Section 2(15) read with Article 45 of Schedule I of the Indian Stamp Act 1899 (separated-share / highest-share-excluded basis); applicable State Stamp Act Schedule overrides where notified (verify State exemplar)
   - Settlement Deed — typically Article 58 of the State Stamp Act Schedule; concessional family-settlement rates
   - Mortgage Deed — Article 40 (or equivalent) ad-valorem on the secured amount; equitable mortgage by deposit of title deeds attracts Article 6 (typically lower)
   - Title Investigation Report — not an instrument; no stamp; produced as a legal opinion document
3. **Resolve registration position** — per Section 17 Registration Act 1908: Gift / Exchange / Partition / Settlement / Mortgage (registered) / Wakf creating immovable property right / Release of share in immovable property of value ≥ ₹100 — COMPULSORILY REGISTRABLE. Easement creating an enduring right — REGISTRABLE. Private Trust — registrable where immovable property is the trust corpus.
4. **Resolve Sub-Registrar circle** — from `case-facts.md` per the location of the property.
5. **Resolve Ready Reckoner / Market Value** — apply the State's Ready Reckoner / Annual Statement of Rates / Circle Rate / Guidance Value / Market Value formula to the Schedule of Property in `case-facts.md`.
6. **Resolve personal-law overlay** — Hindu (Hindu Succession Act 1956 + Hindu Mitakshara / Dayabhaga school) / Muslim (Mussalman Personal Law (Shariat) Application Act 1937 + Sunni / Shia sub-school) / Christian (Indian Succession Act 1925) / Parsi (Indian Succession Act 1925 with Chapter III-A overlay) / Sikh / Buddhist / Jain (Hindu personal law applies by default) — per `case-facts.md`.
7. **Resolve coparcener / family-tree discipline** (for Partition / Settlement / Wakf-alal-Aulad).
8. **Resolve mutation discipline** — instrument is to be registered with Sub-Registrar + mutation entry is to be effected in revenue records / society / co-operative housing society records.
9. **Pre-substitute placeholders** into the format-shell from `case-facts.md`.
10. **Hand off to Drafter** — `format-shell.md` is now ready; the Drafter writes the actual content into it.

## Anti-classification rule

The Format agent does NOT classify the instrument. The user / the orchestrator names the instrument type via the trigger phrase (e.g. *"draft gift deed"* / *"draft trust deed"* / *"draft mortgage deed"* / *"draft partition deed"*). Misclassification by the user produces a wrong-shape draft — that is acceptable; classification is the user's professional call, not the plugin's.

## Saving output

Save `format-shell.md` via `save_artifact(case_folder, "format-shell.md", <content>)` (see `_drafting_common/SKILL.md` for output-pairing rules).
