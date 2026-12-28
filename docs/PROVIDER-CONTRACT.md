# Provider and CleanPlay capability contract

> Internal document revision: rev.2 · External document version: 0.1.0 · Last edited: 2026-12-28T12:56:36+00:00 · Status: Planning evidence

## Planned interface (not implemented)

Provider adapters expose a stable provider identifier, typed media identity, declared operation capabilities, evidence/qualification revision and explicit unsupported reasons. Use separate capabilities for metadata search, channel feed, play, authorized download, background audio, subtitles, sponsor metadata, promoted-entry filtering and supported advertisement filtering. Capabilities are scoped to provider, content rights, device and connection mode; unknown defaults to unavailable. Official API/embedded playback retains required playback integrity. No DRM or paid-content entitlement bypass. No silent provider switch.

CleanPlay is mandatory at the initial playback milestone and shared on mobile/TV. Default supported ad categories enabled; sponsor skip configurable and segment metadata optional with explicit network consent. A policy decision has category, availability, user setting, source, reason and optional undo; never treat absent metadata as proof of an ad-free stream. Preserve intended content, respect channel exceptions, reject malformed or overlapping intervals, and retain user-initiated seek control. Explain unsupported operations and allow normal eligible playback. No external VPN, root, extension or paid tier required.

## Initial acceptance matrix (planned)

| Source | Admission condition |
| --- | --- |
| Local/owner-authorized synthetic media | First deterministic playback, timeline and policy fixture; no network required |
| PeerTube | Instance/API and content-specific capabilities, supported codecs, terms and authorization |
| YouTube official API/embedded player | Preserve provider-required ads and playback integrity; disclose unsupported CleanPlay capabilities |
| Other YouTube access candidates | Separate rights/terms, security, reliability and technical review before any live integration |
| SoundCloud, Bandcamp, MediaCCC | Provider-specific consent, licensing and availability; no blanket download or filtering claims |

Test cases: unknown capability; unsupported operation; expired metadata; provider timeout; invalid/duplicate segment intervals; channel override; user seek/undo; legitimate content preserved; playback continuity; offline cache; privacy-mode consistency; no tracking; mobile/TV policy parity. No real provider stream tests yet.

See [playback acceptance](PLAYBACK-ACCEPTANCE.md) for shared policy, deterministic local fixtures, lifecycle and D-pad expectations. No runtime evidence.
