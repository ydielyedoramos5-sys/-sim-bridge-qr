# Changelog

## 0.0.11 — 2026-12-19
- Added bounded recursive DER TLV tree inspection; primitive payloads remain opaque.
- Added depth and node-count limits plus five new structural tests.
- Full local suite: 64/64 on Python 3.13.5.
- Updated GSMA/TCA research, including SGP.41 IFPP as a separate research track.
- Clarified that the generic DER tree is not a SAIP parser or ASN.1 schema validator.

## 0.0.10 — 2026-12-18
- Added bounded, read-only generic DER TLV structural inspector for synthetic fixtures.
- Added 11 parser-boundary tests; full suite: 59/59.
- Updated GSMA/TCA findings and clarified Osmo-SMDP+ security limitations.
- Explicitly distinguishes generic DER structure checks from SAIP/schema validation.

## 0.0.9 — 2026-12-17
- Added research note 009 with verified GSMA/ETSI references, pySim/SAIP workflow and Osmo-SMDP+ security limitations.
- Defined SBL-EXP-006 as a read-only, offline reproducible experiment; not yet executed.
- Clarified that the previous 48/48 result is historical; no fresh local rerun was possible in that environment.

## 0.0.8 — 2026-12-16
- Added informational GSMA version matrix for Consumer v2.7, Consumer v3.1 and IoT v1.3.
- Added eight version-pair/input tests.
- Added bilingual release notes and research note 008.
- Clarified that no SAIP/DER parser, pySim integration, RSP server or physical eUICC testing exists.
