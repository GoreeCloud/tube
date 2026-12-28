# Dependency admission checkpoint

> Internal document revision: rev.4 · External document version: 0.1.0 · Last edited: 2026-12-28T13:05:13+00:00 · Status: Candidate qualification only

## NewPipeExtractor v0.27.2

GitHub latest non-prerelease returned v0.27.2, published 2026-12-19, tag commit [e76654f392ba369199e9bbbed4fcd846cfc3b10d](https://github.com/TeamNewPipe/NewPipeExtractor/tree/e76654f392ba369199e9bbbed4fcd846cfc3b10d). This is distinct from the previous development-head review. Ten exact-tag file bytes were validated against Git blob identities (README, LICENSE, four build/configuration files, NewPipe.java, StreamingService.java, Downloader.java, StreamInfo.java). README, build-script license grant, publication POM and representative NewPipe.java/StreamInfo.java notices agree on GPL-3.0-or-later. Downloader/StreamingService do not carry comparable notices at their leading lines; inspect full file and project-wide provenance rather than assuming all files are covered. No import or execution.

The initial Maven Central release-coordinate probe returned 404 for POM/JAR/digest/signature. Upstream README documents release distribution through JitPack and snapshot distribution via Sonatype. At the documented JitPack coordinate `com.github.teamnewpipe:NewPipeExtractor:v0.27.2`, the POM and JAR returned HTTP 200; SHA-256 sidecar and detached signature probes returned 404. Local SHA-256: `e12eecefc24f4c6afde0b06b1b54ccce8c95e25e0a8a3460dcb14190808444d1`. ZIP CRC/readback passed, 491 entries, 442 Java 17 classfiles, Kotlin module metadata present; no path named LICENSE or NOTICE was found. A local hash is not publisher authentication; absence of notice filenames is a distribution compliance review item, not proof of a license violation. Source README SHA256 `3db72ed0268c6f0cff82c9b4dfe26f4fa2e9d9721bb7fde9cfc9cfc70dd101a1`; root LICENSE SHA256 `3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986`. Published artifact source correspondence and reproducibility remain unverified.

| Direct POM dependency | Version |
| --- | --- |
| Kotlin stdlib | 2.5.0 |
| TeamNewPipe nanojson | e9d656ddb49a412a5a0a5d5ef20ca7ef09549996 |
| jsoup | 1.24.1 |
| jsr305 | 3.0.2 |
| protobuf-javalite | 4.37.0 |
| rhino | 1.8.1 |
| rhino-engine | 1.8.1 |

Full transitive graph, provenance, grants, notices, vulnerability data and artifact locks remain open. Prefer exact-source reproducible builds in an isolated runner and compare output; do not execute unknown dependencies or weaken verification.

## gc-ui v1.3.0 coexistence

Release tag commit d5453dba7bf9dd2be63e0c528c3aae874fef9f37; five payloads previously verified against SHA256SUMS and SHA512SUMS. AAR SHA256 `7ce12ac34e4839c54be93565116fa5e772bcae55da8446f0fff781764ec52a04`. gc-ui POM states MIT and Kotlin stdlib 2.2.10; nested classes.jar contains 45 Java 17 classfiles. Shared bytecode level is not proof of Kotlin metadata/compiler/ABI compatibility. Prefer a single supported compatible toolchain after consumer compile, dependency conflict/lock, API, Android API 26 and TV tests. No forced downgrade or suppression of metadata checks. If incompatibility is confirmed, use supported compatible versions or propose isolated build boundary after architecture/security review. Do not replace the shared first-party UI.

## Provider admission

Official YouTube API policies and policy guide checked 2026-12-28: restrict altering advertising/playback, background playback and unauthorized downloads/offline storage. [Policy](https://developers.google.com/youtube/terms/developer-policies), [guide](https://developers.google.com/youtube/terms/developer-policies-guide). Keep CleanPlay mandatory for eligible supported sources, distinguish sponsor metadata and platform ads, do not mislabel unsupported playback as ad-free; alternate access requires separate eligibility review. No live provider testing, credentials, DRM or paid entitlement bypass.

## Next gate

Retain docs-only PR while founder artwork approval remains outstanding. Technical admission requires source provenance and reproducible distribution, full dependency/SBOM/license review, toolchain conflict checks, synthetic fixtures, real Android/TV testing and all applicable provider rights. No executable application or external deployment.

See [candidate supply-chain review](DEPENDENCY-SECURITY.md) for nine-component inventory, preliminary advisory results and remaining license/provenance gates.

See [source provenance checkpoint](SOURCE-PROVENANCE.md) for exact source archive and published source-JAR correspondence, repeat binary retrieval and remaining reproducibility gates.

See [native playback artifact review](NATIVE-DEPENDENCIES.md) for Media3 and TV Material candidates independent of the unqualified extractor.
