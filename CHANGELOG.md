# Changelog

All notable changes are recorded here. VERSION is the sole release-version source; package/CLI/plugin projections must agree. No historical release is inferred from commits.

## Unreleased

## 2026.12.9 - 2026-12-09

- Admit stock Hermes 1.0.0 in the native plugin manifest. Run the provider registration, Discord ingress and offline acceptance checks against the pinned 1.0.0 release. Verify the corresponding immutable plugin release on each supported 0.23.x host.

## 2026.12.8 - 2026-12-08

- Port `2026.12.8` to the stock Hermes 0.23.6 speech namespace, enforce an exact host compatibility declaration, and retain `2026.11.9` as the legacy 0.23.4/0.23.5 line. Add real native-loader/provider registration and missing-dependency controls, plus legacy-host compatibility CI. No fallback aliases or platform fork.

- Fix #83: route complete-file TTS through readiness filtering before stream-first v3/REST selection; preserve voice/model/role and explicit constraints, repair multipart Ogg output, avoid replaying accepted work, and align SDK/CLI/native readiness with saved WAV-rate controls.

- Fix #98: automatically dispose eligible owned S3 upload versions after recognition and abandoned local TTS fragments; preserve active/uncertain operations, final outputs and explicit cleanup opt-outs. Retry cleanup without new paid speech submissions. Align failure regressions with the approved cleanup contract and remove unconditional retention claims.

- Run isolated native CLI setup/rollback tests with stock lazy-install suppression and launcher-managed dependency protection; verify that dependency mutation is refused without changing configuration.

- Fix #81: automatic recording recognition admits inline audio before using configured S3; reserve optional uploads for explicit inline-size failures, preserve explicit storage/recovery, and document provider limits separately from client wire guards.

- Add S3 bucket/prefix setup with skill defaults, higher-priority env coordinates, scoped access probes and bucket creation via static credentials; keep endpoint in skill configuration instead of env.

- Default account-key responses to generated files in `~/secrets`, retain no-overwrite behavior and ordinary filesystem permissions, and add separate offline `apply-key` env application with exact credential mappings, shared folder-ID preservation and gateway startup guidance.

## 2026.11.9 - 2026-11-09

- Maintain the complete voice catalog with conditional API/model/language/role availability and a refresh procedure; generate optional previews on request. Use quoted installed-path examples with YS.

- Add a profile-scoped `yandex_speech_ssml` plugin tool for XML pronunciation on stock Hermes, with live read-only preference resolution, owned Opus output and explicit final-response media delivery instructions; keep the built-in plain-text tool unchanged.

- Add explicit read-only account/key inspection and setup planning, plus scoped API/static-key creation into exclusive protected files; keep grant/expiry evidence separate from actual method execution and never retry uncertain creation. Correct readiness to report delivered recording partition support.

- Add explicit v3 inline recording partitions with exact full-wire admission, complete sample coverage, durable parent/child recovery without rebilling accepted audio, timed overlap reconciliation and visible partition-local speaker identities; make size-limit errors actionable through storage/split CLI commands.

- Surface native streaming failures during audio feeding or preview; preserve the first safe cause through cleanup/cancellation, keep finalization nonraising and prevent cancellation races from committing success.

- Route recorded auto requests through capability-compatible gRPC/REST/raw-text fallback, retain pre-acceptance reasons, stop after accepted/uncertain work, and keep CLI recovery pointers specific to actual asynchronous jobs.

- Add SDK-independent REST v3 recording recognition, explicit durable v2/S3, version-preserving recovery across gRPC/REST, exact JSON-wire admission and genuine metadata enforcement; prepare WAV as headerless PCM for v2 and scope native storage credentials to the owning Hermes profile.

- Add public owned-upload receipts, conditional no-clobber S3 creation, metadata-based uncertain-upload recovery and explicit exact-version cleanup after durable recognition; retain unversioned sources safely.

- Recognize split recordings through exact 30-second PCM windows with five-second overlap; retain adjacent-boundary alternatives, cut-word evidence and legitimate repeated speech without invented timing.

- Drain workers registered during concurrent stream cancellation/finalization before closing worker admission; retain the existing shutdown deadline and genuine timeout errors.

- Remove the cancelled skill-owned Hermes configuration writer and enrollment switches. Use stock Hermes plugin admission/configuration CLI; verify installed-wheel STT/TTS registration, repeatability and profile/credential isolation without platform patches. Standalone readiness diagnostics remain available.

- Register paired native Hermes STT/TTS providers with profile-scoped defaults/secrets, per-call synthesis clients, protected actual output paths and eligible 24 kHz PCM streaming.

- Preserve native pronunciation controls, stressed words and internal pause context across file/duration/streaming request boundaries; reject oversized indivisible controls.
- Add opt-in synthetic evidence for server/default and external EOU, word timing, literary refinement correlation and final drain; measure FULL_DATA separately.

- Add synthesis API v3 REST/gRPC complete files, explicit LiveTTS model/voices, direct MP3, WAV length finalization, structural v1 SSML, safe long-text assembly and incremental 24 kHz gRPC PCM.

- Establish the development baseline: MIT, skill documentation, optional dependency profiles, HOME/workspace configuration and acceptance coverage.
- Add gRPC v3 recording recognition with private job receipts, restart recovery, complete result drain, original-media timing and two-speaker exports.
- Add bounded arriving-audio preparation and external-EOU completion, cancellation, previews and a native Hermes 0.23.0 STT provider.
- Preserve explicit REST and synthesis entry points; correct service-account folder handling, raw/literary provenance, wrapper defaults and output preservation.

Live meeting recording and additional Discord conversation modes remain next-release work.

## 0.1.0 - 2026-11-09

Published with an incorrect version identifier. Superseded by 2026.11.9 under the owner's YYYY.M.D[-N] calendar-versioning policy; the original tag is retained.
