# SIM Bridge Lab — Research Note 008
**16 December 2026 | Version-awareness and reproducibility review**

## Scope
Reviewed archived v0.0.7 source, reran tests, and added an informational standards-version matrix. No RSP, SAIP, ASN.1 parser, SM-DP+, or card interface was implemented.

## Recovered baseline
The recovered v0.0.7 ZIP contained 21 files. On Python 3.13.5, `python -m unittest discover -v` ran **40 tests successfully** in 0.174 s. The earlier Python 3.12.16 statement is historical, not reproduced here.

## Standards finding
The GSMA catalogue lists separate tracks. Consumer v2 uses SGP.21 v2.7 with SGP.22 v2.7; AN-2026-05 v1.0 (19 May 2026) addresses an ASN.1 issue in SGP.22 v2.7. Consumer v3.1 is a separate pair. IoT is separate again: SGP.31 v1.3 and SGP.32 v1.3 (22 May 2026). Do not mix generations.

`standards.py` is only a local reference matrix. It does not validate normative conformance, ASN.1 modules, certificate chains, protocol messages or device behaviour.

## UICC/eUICC and authorized provisioning
UICC is the secure card platform. eUICC adds a protected environment and lifecycle for remotely provisioned profiles. In consumer RSP, the LPA mediates device/user interactions with the eUICC and remote provisioning infrastructure; SM-DP+ prepares and securely delivers operator-authorized profiles. Fabricated metadata cannot create an operator subscription. Production requires operator authorization, appropriate PKI/certification and compliant eUICC/device/server implementations.

## pySim, SAIP and Osmo-SMDP+
pySim documentation describes profile packages as ASN.1 DER sequences of profile-element objects and identifies SAIP as the TCA interoperable profile format. It points to public TS.48 test profile examples. No fixture was downloaded or parsed in this iteration. Osmo-SMDP+ is experimental, not evidence of a production-certified GSMA SM-DP+ service. Pin pySim revision, dependencies, fixture hashes/licence and specification family before isolated testing.

## New files and tests
- `standards.py`: consumer-v2, consumer-v3 and IoT version tracks.
- `test_standards.py`: eight version-pair/input tests.
- `RESEARCH_008.md`: this note.
Total suite: **48 tests** (40 baseline + 8 new). Run `python -m unittest discover -v` from `lab/`.

## Limitations and safety boundary
Synthetic data only. No commercial SIM credentials, IMSI/ICCID secrets, operator keys, live-subscription APDUs, public mobile networks or external provisioning systems accessed. No physical card/eUICC, private cellular network, pySim execution, SAIP DER parsing or Osmo-SMDP+ deployment tested. Existing HMAC/checkpoint limitations remain. Matrix is informational, not a compliance claim.

## Operator collaboration path
Request a supervised discussion with the operator's eSIM/core-network team; establish support for consumer RSP; define a sandbox and test subscriptions; allocate authorized test eUICCs; agree PKI/security roles; define consent-based number migration and rollback. SIM Bridge would be orchestration/audit prototype only; operator issues and authorizes the replacement profile. No operator contacted; no commitment made.

## Next steps
1. Pin pySim commit/dependencies; record hashes and licences for public TS.48 fixtures.
2. Inspect fixture metadata offline with SAIP tool; preserve originals and hashes.
3. Add read-only fixture inventory and parser-result report; do not synthesize installable profiles.
4. Improve rollback resistance with independently protected monotonic anchor.
5. Only with written authorization, evaluate test eUICC and isolated-network integration.

## Sources
- GSMA specifications catalogue: https://www.gsma.com/solutions-and-impact/technologies/esim/esim-specification/
- GSMA SGP.22 v2.7: https://www.gsma.com/solutions-and-impact/technologies/esim/gsma_resources/sgp-22-v2-7/
- GSMA application notes: https://www.gsma.com/newsroom/gsma_resources/application-note/
- pySim SAIP tool: https://github.com/osmocom/pysim/blob/master/docs/saip-tool.rst
- pySim docs: https://downloads.osmocom.org/docs/pysim/master/html/
- TCA: https://trustedconnectivityalliance.org/
