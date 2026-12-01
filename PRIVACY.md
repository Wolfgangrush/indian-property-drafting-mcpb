# Privacy Policy

This connector follows the canonical wolfgang_rush privacy policy.

**Full text:** <https://wolfgangrush.github.io/privacy/>

## Summary

- **Data collected:** none
- **Server operated by Publisher:** none
- **Telemetry / analytics:** none
- **Third-party sharing:** none
- **Data retention:** none

The MCP server runs on the user's machine and the Publisher (wolfgang_rush) never receives any user data. However, the case documents you load are sent to the AI model you use (Claude or Gemini), and the model sees real names, numbers, and figures.

## Claude memory · chat history · uploaded files

This connector does **not** read, query, or extract data from Claude memory, chat history, conversation summaries, or user-uploaded files outside the case folder. It operates **only** on files the user explicitly places in the case-folder argument passed to its tools (`read_case_folder(path)` and equivalents).

## Data handling & optional manual pseudonymisation

This connector does **not** perform automatic pseudonymisation, three-layer firewalling, or local-only re-substitution. Case documents you load into the conversation are sent to the AI model you use (Claude or Gemini), which sees real names, numbers, and figures. Any `[Placeholder]` labels used in `case-facts.md` are a drafting aid, **not** a privacy control — every pipeline stage reads `case-facts.md`.

If confidentiality requires it, remove or mask client identifiers before loading documents into the case folder or conversation. You can use the separate `pseudonymisation-gateway` repository by hand as an optional manual step for that purpose.

## Contact

wolfgangrush@gmail.com
