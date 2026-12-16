---
title: "mb-1-fda-f-045-specification"
updated: "2026-12-16"
doc-id: "mb-1243d8c8"
---
# mb-1-fda-f-045 — Specification

- The microphone records in the browser; the audio is sent to the instance, which sends it to Groq Whisper for transcription and discards the audio.
- The reply is read by the browser's `SpeechSynthesis` by default. With the natural voice switched on, the instance calls Groq's speech service with the voice the client chose and returns the audio.
- Mybizz's Groq key is in the instance's Vault; Groq usage is reported to Mgmt.
- No voice is ever cloned or imitated (Hard Rule 12).
