# Architecture

> Internal document revision: rev.2 · External document version: 0.1.0 · Last edited: 2026-12-28T12:56:36+00:00 · Status: Planning

Planned Kotlin/Jetpack Compose/Compose for TV, Material 3 Expressive mobile, Media3, Room/SQLite, DataStore, WorkManager, coroutines/Flow and OkHttp. Shared modules for domain, player, provider contract, local data, CleanPlay policy, downloads, recommendation, sync and diagnostics; separate app entry points. Candidate adapters YouTube, PeerTube, SoundCloud, Bandcamp, MediaCCC and local media subject to capability and source rights. Separate user-owned durable data from ephemeral provider data; typed errors, explicit unsupported capabilities, bounded concurrency and no silent privacy-mode fallback. Optional service only when existing platform services cannot suffice. No code or pinned dependencies yet.

See [playback acceptance](PLAYBACK-ACCEPTANCE.md) for local-first milestone, session ownership, provider boundary and build admission sequence.
