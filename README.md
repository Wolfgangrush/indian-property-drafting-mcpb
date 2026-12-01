<div align="center">

<img src="docs/banner.png" width="820"/>

**A strict six-agent drafting pipeline for Indian property & conveyancing deeds and title investigation reports.**

Visit the live site: [wolfgangrush.github.io](https://wolfgangrush.github.io)

</div>

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Pipeline](https://img.shields.io/badge/pipeline-6%20agents-2ea44f)
![Instruments](https://img.shields.io/badge/instruments-Property%20%26%20Conveyancing-orange)
![Artifacts](https://img.shields.io/badge/artifacts-6%20named-informational)

</div>


# wolfgang_rush — Indian Property & Conveyancing Drafting

**MCPB Desktop Extension** for Indian advocates using Claude Desktop App. Local MCP server. Zero publisher data collection.

> *Also available as a Claude Code Plugin:* *[github.com/Wolfgangrush/indian-property-drafting](https://github.com/Wolfgangrush/indian-property-drafting)*

## What this connector does

Gift, mortgage, partition, settlement, exchange, release, easement, wakf, private-trust deeds + title-investigation reports. Stamp + Registration + Suraj Lamp compliance. 8 State exemplars.

## Case types

- `gift-deed` — Gift deed under Section 122 Transfer of Property Act 1882
- `mortgage-deed` — Mortgage deed (English / simple / equitable) under Sections 58-104 TPA
- `partition-deed` — Partition deed for co-owned / ancestral / joint family property
- `settlement-deed` — Settlement deed under Section 17 Registration Act
- `exchange-deed` — Exchange deed under Section 118 TPA
- `release-deed` — Release deed / relinquishment instrument
- `easement-deed` — Easement deed under the Indian Easements Act 1882
- `wakf-deed` — Wakf deed under the Wakf Act 1995
- `private-trust-deed` — Private trust deed under the Indian Trusts Act 1882
- `title-investigation-report` — Title-investigation report (advocate's certificate of title)

## Install

1. Claude Desktop App → **Settings → Extensions → Install Extension**
2. Select `wolfgang-indian-property-drafting.mcpb`
3. Enable

## System requirements

Claude Desktop App ≥ 0.10.0 · Python ≥ 3.10 · `pandoc` for .docx · `pdftotext` for PDF case-files (optional)

## Privacy

Zero data collection by the publisher (`wolfgang_rush`). Note that case documents you load into the pipeline are sent to the AI model you use (Claude or Gemini), which sees real names, numbers, and figures; there is no automatic pseudonymisation. Canonical policy: **<https://wolfgangrush.github.io/privacy/>**


## Architecture · how the six agents work

This connector runs a strict six-agent pipeline orchestrated through its local MCP server:

| Agent | What it does | Output |
|---|---|---|
| **Reader** | Reads every input document. Extracts structured facts with per-document audit log. Records optional statute PDFs if present in `laws/` (advisory; does not halt). | `case-facts.md` |
| **Format** | Loads the case-type-specific skill + State exemplar + pleading base. Maps Reader's facts into the format placeholders. | `format-shell.md` |
| **Drafter** | Writes the first complete draft — Title, Parties Block, Recitals with title-chain narrative, Operative Clauses, Schedule of Property, Warranties, Stamping & Registration notes, Witnesses, Signatures (or Title Investigation Report sections). | `draft-v1.md` + `draft-v1.docx` |
| **Verifier** | Anti-hallucination firewall. Compares draft-v1 against case-facts.md fact-by-fact. Flags hallucinated dates, fabricated citations, unsupported assertions, orphan annexure markers, missing factual basis. | `verification-report.md` |
| **Refiner** | Applies every Verifier flag. Polishes language to formal Indian conveyancing register. Strips AI-style markers. | `draft-v2.md` + `draft-v2.docx` |
| **Overseer** | Reads draft-v2 with opposing-counsel lens. Finds attackable defects, contradictory facts, missing recitals, or stamp/registration gaps. Suggests hardening. | `opposing-notes.md` + `final-draft.docx` |

The pipeline is **forced by the connector itself** — the `get_agent_instructions()` tool is the mandatory first call when you ask for a draft and returns a step-by-step orchestration script that names every agent's tool call. The Drafter cannot legitimately produce final output without the Reader having saved `case-facts.md` first. The `save_artifact` tool's allow-list rejects standalone python-docx or JavaScript generator scripts.

→ **Full pipeline architecture: [wolfgangrush.github.io/mcpb/agents/](https://wolfgangrush.github.io/mcpb/agents/)**

## Data handling & optional manual pseudonymisation

This connector does **not** perform automatic pseudonymisation, three-layer firewalling, or local-only re-substitution. Specifically:

- Case documents you load are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures.
- Any `[Placeholder]` labels in `case-facts.md` (such as `[Party-A]` or `[Address-Placeholder]`) are a **drafting aid**, NOT a privacy control — every downstream agent reads `case-facts.md`.
- If confidentiality requires masking client identifiers, remove or mask them **before** loading documents into the conversation or case folder. You can use the separate `pseudonymisation-gateway` repository by hand as an optional manual step.

## ⚖️ DPDP Act 2023 — what this means for you

**Publisher position.** wolfgang_rush, in its capacity as software publisher, is **neither a Data Fiduciary nor a Data Processor** under the DPDP Act 2023 in respect of this connector. The connector MCP server runs on your machine. There is no wolfgang_rush server, no telemetry, no API endpoint that the publisher controls. Section 2(i) requires "determining purpose and means of processing" — wolfgang_rush determines neither.

**User position.** You — the advocate using this connector — are the **Data Fiduciary** for your own client's personal data. This was true before installing the connector and remains true after. Your obligations under Sections 4, 5, 6, 8, 9, 11, 13 of the DPDP Act 2023 continue independent of this connector.

**What the connector helps with.** Local MCP server execution with zero publisher telemetry supports your minimisation posture against third-party tool servers, and the Reader's per-document audit log supports data-accuracy tracking (Section 8(8)). Because loaded documents are sent to your AI model provider, if you wish to apply pseudonymisation as a Section 8(5) safeguard, mask client identifiers manually before loading documents (for example using the separate `pseudonymisation-gateway` repository).

**What the connector does not do.** It does not automatically pseudonymise or redact client data, and does not, by itself, satisfy any DPDP notice / consent / grievance-redressal obligation. Those remain yours to operationalise. It does not cover the AI model operator's (e.g., Anthropic's or Google's) position as model host — that is governed by your model provider's own terms.

→ **Full DPDP applicability analysis: [wolfgangrush.github.io/mcpb/dpdp/](https://wolfgangrush.github.io/mcpb/dpdp/)**

## Multilingual install guides

[हिन्दी](https://wolfgangrush.github.io/mcpb/hi/) · [मराठी](https://wolfgangrush.github.io/mcpb/mr/) · [தமிழ்](https://wolfgangrush.github.io/mcpb/ta/) · [తెలుగు](https://wolfgangrush.github.io/mcpb/te/) · [বাংলা](https://wolfgangrush.github.io/mcpb/bn/) · [ગુજરાતી](https://wolfgangrush.github.io/mcpb/gu/) · [ಕನ್ನಡ](https://wolfgangrush.github.io/mcpb/kn/) · [ਪੰਜਾਬੀ](https://wolfgangrush.github.io/mcpb/pa/) · [മലയാളം](https://wolfgangrush.github.io/mcpb/ml/) · [اردو](https://wolfgangrush.github.io/mcpb/ur/)

## ⚠️ AI verification disclaimer · Data handling notice

> **⚠️ AI can make mistakes — please verify the information before execution or registration.**
> Every draft produced by this connector is a STARTING POINT. The Verifier
> agent runs an anti-hallucination firewall and the Overseer agent runs an
> opposing-counsel review, but neither replaces an advocate's independent
> verification of statutory references, citation accuracy, factual fidelity,
> and conveyancing / stamp / registration compliance.
> The advocate remains responsible for the contents.
>
> **Data handling notice.** Case documents you load are sent to the AI model
> you use (Claude or Gemini), which sees real names, numbers, and figures.
> `[Placeholder]` labels in `case-facts.md` are a drafting aid, NOT a privacy
> control. If client confidentiality requires masking identifiers, remove or
> mask them before loading documents (e.g., manually via the separate
> `pseudonymisation-gateway` repository).

## Examples

Three example prompts that demonstrate core functionality. Full prompt text with expected tool sequence is in `SAMPLE-CASES/README.md`.

- *"Draft a gift deed under Section 122 of the Transfer of Property Act 1882."*
- *"Draft a mortgage deed under Sections 58–104 of the Transfer of Property Act 1882."*
- *"Draft a partition deed for co-owned / ancestral / joint family property."*

See `SAMPLE-CASES/README.md` for the full prompt text and the expected tool-call sequence the Anthropic reviewer can use to exercise the pipeline end-to-end.

## License

MIT.

## Publisher

**wolfgang_rush** — independent open-source legal-tech publisher. Contact: wolfgangrush@gmail.com

## Source

<https://github.com/Wolfgangrush/indian-property-drafting-mcpb>

## Sample cases

See `SAMPLE-CASES/`.
