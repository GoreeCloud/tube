# Candidate supply-chain inventory and security review

> Internal document revision: rev.2 · External document version: 0.1.0 · Last edited: 2026-12-28T12:52:17+00:00 · Status: Incomplete candidate qualification

## Evidence

On 2026-12-28 the published extractor POM yielded seven direct dependencies. All seven JARs and their POMs were retrieved; all seven archives passed ZIP CRC checks. Kotlin stdlib additionally declares annotations 13.0; retrieved JAR passed CRC, POM contains no dependency entries. Rhino Engine declares Rhino, already in the direct list. jsoup declares optional re2j and provided jspecify, plus test dependencies; no claim of their runtime resolution. Protobuf's parent POM declares BSD-3-Clause. Parent POMs and effective Gradle resolution, variant selection, optional/provided dependencies, plugins and complete transitive graph remain unaudited.

| Coordinate | Version | License evidence (not full file audit) | SHA-256 sidecar |
| --- | --- | --- | --- |
| com.github.teamnewpipe:NewPipeExtractor | v0.27.2 | GPL-3.0-or-later: release README, POM and sampled notices | unavailable |
| org.jetbrains.kotlin:kotlin-stdlib | 2.5.0 | Apache-2.0 | unavailable |
| com.github.TeamNewPipe:nanojson | e9d656ddb49a412a5a0a5d5ef20ca7ef09549996 | Apache-2.0 sampled JsonParser.java header; no root license file or POM grant observed | unavailable |
| org.jsoup:jsoup | 1.24.1 | The MIT License | matching SHA-256 sidecar |
| com.google.code.findbugs:jsr305 | 3.0.2 | The Apache Software License, Version 2.0 | unavailable |
| com.google.protobuf:protobuf-javalite | 4.37.0 | BSD-3-Clause protobuf-parent POM; child has no explicit license declaration | unavailable |
| org.mozilla:rhino | 1.8.1 | Mozilla Public License, Version 2.0 | matching SHA-256 sidecar |
| org.mozilla:rhino-engine | 1.8.1 | Mozilla Public License, Version 2.0 | matching SHA-256 sidecar |
| org.jetbrains:annotations | 13.0 | Apache-2.0 POM | not queried |

Only jsoup, Rhino and Rhino Engine matched a retrieved SHA-256 sidecar. Sidecars for the other four direct dependencies returned HTTP 404; extractor sidecar and signature previously returned HTTP 404; annotations sidecar not queried. A digest retrieved from the same repository is not independent publisher authentication. Preserve exact bytes, verify trusted signatures/reproducible builds, lock graph, and review all license/notice obligations before admission.

Nanojson pinned source commit e9d656ddb49a412a5a0a5d5ef20ca7ef09549996 exists. GitHub license endpoint returned 404 and tree has no root LICENSE/COPYING/NOTICE path; POM has no explicit grant. Sampled JsonParser.java contains Apache-2.0 notice. Do not treat one header as full rights verification. Rhino and Rhino Engine POMs indicate MPL-2.0; verify file-specific obligations and secondary-license eligibility before GPL combination. Protobuf child POM inherits license evidence from parent; check actual file grants. No dependency imported or executed.

## Advisory screening

Eight exact Maven coordinate/version OSV batch queries and eight GitHub reviewed-advisory queries succeeded with no matching entries, plus one query to each for annotations 13.0. Nine packages, eighteen queries, zero returned matches in each database. These are bounded point-in-time queries, not proof of vulnerability absence, source integrity or complete graph coverage. JitPack identifiers may be poorly covered. Refresh before build/release and integrate Wardveil when qualified. Sources: https://api.osv.dev/v1/querybatch and https://docs.github.com/en/rest/security-advisories/global-advisories.

## Inventory quality correction

Syft v1.57.2 offline standalone JAR scan produced a CycloneDX 1.7 result with a filename-derived Maven identity (NewPipeExtractor-v0, 27.2) inconsistent with verified POM coordinate. It did not resolve the declared dependency graph. Do not use it as a release SBOM. Corrected POM-based [candidate inventory](evidence/extractor-v0.27.2-candidate-inventory.json) explicitly marks incomplete admission and records local SHA-256 and evidence for nine components; SHA-256 `5ef7aff3ac6f2928afb2dc11a4c1815acfbba2e1aa418e6fa8a898d2268fb4b5`. This is not an official CycloneDX or SPDX SBOM. Generate validated resolved SPDX/CycloneDX from actual build only after artwork and dependency admission gates.

## Next gate

Verify artifact provenance and corresponding source, all file-specific grants, effective dependency graph, signed/locked artifacts, full vulnerability assessment, compatibility and synthetic/native device testing after founder artwork approval. Do not execute or incorporate unqualified dependencies. No application source, install, runtime, release or deployment.

See [source provenance checkpoint](SOURCE-PROVENANCE.md) for JitPack build status, source JAR correspondence and repeat download evidence; no independent binary authentication.
