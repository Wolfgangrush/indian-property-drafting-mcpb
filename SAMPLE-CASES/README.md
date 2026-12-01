# Sample Cases — Reviewer Examples

Three anonymised fact patterns. All party names are placeholders.

## Example 1 — gift-deed

> *"Use the connector to draft a gift deed (Gift deed under Section 122 Transfer of Property Act 1882). Use anonymised placeholders for party names and figures."*

Tool sequence: `get_agent_instructions()` → `create_case_folder("gift-deed")` → `get_case_type_format("gift-deed")` → `get_pleading_base()` → Reader (`save_artifact("case-facts.md")`) → Format (`save_artifact("format-shell.md")`) → Drafter (`save_artifact("draft-v1.md")` + `save_draft_as_docx("draft-v1.docx")`) → Verifier (`save_artifact("verification-report.md")`) → Refiner (`save_artifact("draft-v2.md")` + `save_draft_as_docx("draft-v2.docx")`) → Overseer (`save_artifact("opposing-notes.md")` + `save_artifact("final-draft.md")` + `save_draft_as_docx("final-draft.docx")`)

## Example 2 — mortgage-deed

> *"Use the connector to draft a mortgage deed (Mortgage deed (English / simple / equitable) under Sections 58-104 TPA). Use anonymised placeholders for party names and figures."*

Tool sequence: `get_agent_instructions()` → `create_case_folder("mortgage-deed")` → `get_case_type_format("mortgage-deed")` → `get_pleading_base()` → Reader (`save_artifact("case-facts.md")`) → Format (`save_artifact("format-shell.md")`) → Drafter (`save_artifact("draft-v1.md")` + `save_draft_as_docx("draft-v1.docx")`) → Verifier (`save_artifact("verification-report.md")`) → Refiner (`save_artifact("draft-v2.md")` + `save_draft_as_docx("draft-v2.docx")`) → Overseer (`save_artifact("opposing-notes.md")` + `save_artifact("final-draft.md")` + `save_draft_as_docx("final-draft.docx")`)

## Example 3 — partition-deed

> *"Use the connector to draft a partition deed (Partition deed for co-owned / ancestral / joint family property). Use anonymised placeholders for party names and figures."*

Tool sequence: `get_agent_instructions()` → `create_case_folder("partition-deed")` → `get_case_type_format("partition-deed")` → `get_pleading_base()` → Reader (`save_artifact("case-facts.md")`) → Format (`save_artifact("format-shell.md")`) → Drafter (`save_artifact("draft-v1.md")` + `save_draft_as_docx("draft-v1.docx")`) → Verifier (`save_artifact("verification-report.md")`) → Refiner (`save_artifact("draft-v2.md")` + `save_draft_as_docx("draft-v2.docx")`) → Overseer (`save_artifact("opposing-notes.md")` + `save_artifact("final-draft.md")` + `save_draft_as_docx("final-draft.docx")`)

## Notes for the reviewer

- All examples use placeholders.
- No external API keys / accounts required.
- `save_draft_as_docx` requires `pandoc`.
- Case documents loaded into the pipeline are sent to the AI model you use (Claude or Gemini), which sees real names, numbers, and figures; `[Placeholder]` labels in `case-facts.md` are a drafting aid, NOT a privacy control. Remove or mask client identifiers before loading if confidentiality requires it (e.g., manually via the separate `pseudonymisation-gateway` repository).

---

## Synthetic case folder for Anthropic reviewer

A fully-fictional, placeholder-only case folder is bundled at:

`SAMPLE-CASES/synthetic-partition-deed-co-owners/`

It contains 2 source documents (.docx) plus a `case-facts-background.md` narrative.

**To exercise the pipeline end-to-end**, point `read_case_folder(path)` at this folder and follow the orchestration script returned by `get_agent_instructions()`. The Reader stage will extract facts, the Format stage will load the case-type SKILL.md template, and the remaining four agents (Drafter → Verifier → Refiner → Overseer) will produce `final-draft.docx`.

All identifiers in the bundled documents are already structural placeholders. The connector does not perform automatic pseudonymisation or local re-substitution; users who want to mask real client identifiers may do so manually before loading documents (for example, using the separate `pseudonymisation-gateway` repository).

