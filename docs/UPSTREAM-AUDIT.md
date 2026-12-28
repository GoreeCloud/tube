# Upstream qualification checkpoint

> Internal document revision: rev.2 · External document version: 0.1.0 · Last edited: 2026-12-28T12:37:59+00:00 · Status: Planning evidence

## Scope and evidence

2026-12-28: authenticated GitHub API read of six upstream repositories, exact default-branch head, recursive tree (not truncated), pinned README and root license bytes, and five recently updated open issue/PR records per project. Root license SHA-256 below verifies retrieved bytes, not rights to every file. No upstream source executed, imported or built; no dependency adopted. These are review revisions, not approved runtime pins.

| Project | Review commit | Root license detection | Root license SHA-256 |
| --- | --- | --- | --- |
| [TeamNewPipe/NewPipe](https://github.com/TeamNewPipe/NewPipe/tree/06b03fd4f8df8d586a21b30e359d9353399c4333) | `06b03fd4f8df8d586a21b30e359d9353399c4333` | GPL-3.0 | `3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986` |
| [TeamNewPipe/NewPipeExtractor](https://github.com/TeamNewPipe/NewPipeExtractor/tree/def45736808393c2fd9bef01377c9fd6749ead47) | `def45736808393c2fd9bef01377c9fd6749ead47` | GPL-3.0 | `3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986` |
| [TeamPiped/Piped](https://github.com/TeamPiped/Piped/tree/6ac2c283dd92429ca4b2ec6ccf05ea9266b60d0a) | `6ac2c283dd92429ca4b2ec6ccf05ea9266b60d0a` | AGPL-3.0 | `8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef` |
| [ajayyy/SponsorBlock](https://github.com/ajayyy/SponsorBlock/tree/2bdc2b8f6c7d4b39eefab8b3f99bb6e4b6a61105) | `2bdc2b8f6c7d4b39eefab8b3f99bb6e4b6a61105` | NOASSERTION | `8ceb4b9ee5adedde47b31e975c1d90c73ad27b6b165a1dcd80c7c545eb65b903` |
| [libre-tube/LibreTube](https://github.com/libre-tube/LibreTube/tree/e8b832c9a3d10c0a5e15019be934fb16d2326d23) | `e8b832c9a3d10c0a5e15019be934fb16d2326d23` | GPL-3.0 | `3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986` |
| [yuliskov/SmartTube](https://github.com/yuliskov/SmartTube/tree/2326bc556cfb530c0845ce78c0895ed9eb1f91c9) | `2326bc556cfb530c0845ce78c0895ed9eb1f91c9` | MIT | `8e3cfc52890feae676fa35c38bf939d9d386a341d7c21a323937b5a9f87dc70d` |

## Decisions

- NewPipeExtractor: primary library candidate; inspect published artifact provenance, transitive dependencies and exact grants before integration. NewPipe and LibreTube: feature, usability and privacy benchmarks; no wholesale fork selected. LibreTube README explicitly says GPLv3 or later.
- SmartTube: TV benchmark only at this checkpoint; root MIT does not cover all embedded modules. Separate license files were observed in chatkit, doubletapplayerview and exoplayer-amzn-2.10.6.
- Piped: optional separate service candidate; AGPL obligations and actual deployment/recovery/security review required. No mandatory proxy.
- SponsorBlock: root license endpoint returns NOASSERTION despite repository metadata GPL-3.0; additional LICENSE-APPSTORE.txt and LICENSE-HISTORY.txt exist. Do not copy its code or dataset until component grants and API/data terms are reviewed. Sponsor skip is distinct from platform-served advertising.
- Official YouTube API restrictions on advertising modification, downloading and background playback require separate capability gating; see https://developers.google.com/youtube/terms/developer-policies. No assumption that alternative methods grant permission. No DRM or paid entitlement bypass.

## Issues translated to requirements

These reports are not reproduced locally. NewPipe #8069: persistent feed filters; LibreTube #8993: autoplay queue progression, #8862: long-list pagination stress, #8996: portable playlist metadata/authorized media handling; Piped #4284: explicit provider outages/recovery; SponsorBlock #2600: validate and deduplicate segment labels.

## Remaining admission checks

Exact source files, dependency locks/artifact hashes, licenses and notices, provider terms and allowed operations, reproducible build, local/TV fixture and real-device acceptance, threat model, MIPS contracts, approved product artwork and native toolchain. Full audit is open.

See [dependency admission checkpoint](DEPENDENCY-ADMISSION.md) for the v0.27.2 exact-tag and distribution review, toolchain mismatch, and unresolved artifact authentication.
