# Source and artifact provenance checkpoint

> Internal document revision: rev.1 · External document version: 0.1.0 · Last edited: 2026-12-28T12:52:17+00:00 · Status: Candidate only; no dependency admission

## Exact source archive verification

Using GitHub's pinned recursive tree API and source archives, I verified every selected .java/.kt/.kts/.proto file by reconstructing the Git blob identity from archive bytes. NewPipeExtractor tag v0.27.2 commit e76654f392ba369199e9bbbed4fcd846cfc3b10d: 503/503; NanoJSON commit e9d656ddb49a412a5a0a5d5ef20ca7ef09549996: 21/21. Zero selected-file mismatches or missing entries. This is not a complete resource, fixture, asset or transitive license audit.

| Project | Leading GPL-3.0-or-later notice or SPDX | Leading Apache-2.0 notice | Unmarked |
| --- | ---: | ---: | ---: |
| NewPipeExtractor | 63 | 2 | 438 |
| NanoJSON | 0 | 20 | 1 |

Leading comments only; not a legal determination. An initial broad text scan misclassified an SPDX string inside a test assertion; restricting classification to leading comments corrected the result. The two Apache notices are in test RateLimiter.java and SmoothRateLimiter.java. NanoJSON has 14 non-test and six test Apache notices; the remaining package-info.java is a documentation-only file without a license notice. The root LICENSE/COPYING/NOTICE file and explicit POM grant are absent in the pinned NanoJSON tree; preserve all notices and obtain documented rights coverage before distribution. NewPipeExtractor has root GPLv3 license and README GPL-3.0-or-later grant, but review unmarked files, resources, generated code and third-party fixtures separately.

## Published source correspondence

The JitPack build-status API returned HTTP 200 and status ok for both exact coordinates and reported the expected Git commits. GitHub commit API reports the extractor commit unsigned, NanoJSON commit verified (valid). Neither establishes a publisher signature for the binary artifacts.

| Project | Source JAR selected entries | Exact byte matches | Explained exceptions |
| --- | ---: | ---: | --- |
| NewPipeExtractor | 364 | 362 | Two Java outputs declare Protobuf 4.37.0 and name schemas tracked at the pinned revision; regeneration unverified |
| NanoJSON | 15 | 15 | None |

No differing matched paths or ambiguous matches. The two generated outputs are PlaylistProtobufContinuation.java and Xtags.java. Repeat binary JAR retrieval using a no-cache request produced identical bytes to the earlier copies; extractor SHA256 e12eecefc24f4c6afde0b06b1b54ccce8c95e25e0a8a3460dcb14190808444d1, NanoJSON SHA256 d495881a322b3c72e5d43284afd7d7021520028ca8b7c6ba861e3fd8d90614d5. Repeat retrieval is not an independent reproducible build or publisher authentication.

## Evidence and admission boundary

[Per-file and published-source evidence](evidence/extractor-nanojson-source-provenance.json) SHA256 2f93a6bddfa8a5393bada3fac1859aeb07ba888ebead539cd68fdbfaf0e10401; 524 selected tracked files, 377 published source entries with exact byte matches, two generated exceptions. No upstream code imported or executed. Next: actual isolated reproducible builds with pinned tools after the applicable approval gates, independently authenticate release artifacts, verify every distributed file's grants and notices, resolve and lock complete dependencies, refresh advisories and validate platform/runtime tests. No application source, installation, release or deployment.
