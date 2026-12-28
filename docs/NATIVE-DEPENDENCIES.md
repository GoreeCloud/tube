# Native playback dependency admission

> Internal document revision: rev.1 · External document version: 0.1.0 · Last edited: 2026-12-28T13:05:13+00:00 · Status: Artifact-level candidate review only

I choose the latest numeric stable version observed directly in Google Maven metadata on 2026-12-28 for each candidate below. Media3 1.11.2 was present; repository latest was 1.12.0-rc02, not selected. The previously indexed Android Developers release page showed 1.11.1; prefer live repository metadata and exact artifact inspection over the older page snapshot. TV Material 1.1.0 was the highest numeric stable version.

| Candidate coordinate | Version | Manifest min SDK | AAR min compile SDK |
| --- | --- | ---: | ---: |
| androidx.media3:media3-exoplayer | 1.11.2 | 23 | 36 |
| androidx.media3:media3-session | 1.11.2 | 23 | 36 |
| androidx.media3:media3-ui | 1.11.2 | 23 | 36 |
| androidx.tv:tv-material | 1.1.0 | 23 | 35 |

All four AAR archives passed ZIP CRC integrity and their retrieved SHA-256 and SHA-1 sidecars matched. All four POMs declare Apache-2.0. Eight exact-version advisory queries (four OSV and four GitHub reviewed) returned no matches; limited point-in-time results, not proof of security. No binaries executed or imported. [Candidate artifact evidence](evidence/native-playback-artifacts.json) SHA-256 57f5d91c19b1020b9bf643f6dee035b80a8f9e968397ab7a514901c238dd0e99. Same-origin digests are not independent authentication.

## Compatibility and privacy

Media3 Session and UI POMs declare Kotlin stdlib 2.2.10, matching gc-ui v1.3.0's declared Kotlin version. TV Material declares Kotlin stdlib 2.1.20, Compose 1.10.3 and minimum AGP 8.6.0; gc-ui's documented Compose 1.13.0 baseline requires actual TV API/ABI and focus compatibility review. All four manifest minimum SDKs are 23, compatible on paper with the proposed API 26 floor; transitive and actual runtime minimum remain unverified. The installed SDK 37.1 is above the AAR minimum compile SDKs, not proof of toolchain resolution.

ExoPlayer declares ACCESS_NETWORK_STATE and WAKE_LOCK. Session declares an exported BluetoothValidationActivity restricted by BLUETOOTH_PRIVILEGED. Review merged manifest, exported component authorization, service/controller allowlists, foreground service behavior and wake-lock release. Initial local-only playback must remain independent of network and Google Play services, with zero outbound requests and no unnecessary network permission. Prefer ExoPlayer and Session as first candidates; Media3 UI is an optional interoperability surface, not a replacement for gc-ui native presentation. Do not add streaming formats, advertising SDKs, effect services or other optional modules before justified scope and admission.

Next: independently qualify the exact Android build tools, resolve and lock the entire variant-specific graph, inspect all licenses/notices and merged manifests, verify trusted source/artifact correspondence, build after artwork approval, test API 26/current phone and TV devices, and validate an actual SBOM. No native code or release produced.

Sources: https://developer.android.com/jetpack/androidx/releases/media3 ; https://developer.android.com/jetpack/androidx/releases/tv ; https://dl.google.com/dl/android/maven2/
