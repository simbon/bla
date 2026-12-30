# Test status — v0.1.0 alpha

## Checks performed

- JavaScript syntax: `npm run check` (five JavaScript files).
- Python syntax checks.
- SHA-256 and size verification of both compressed engine models in the supplied repository snapshot.
- Original static layout rendered for desktop and mobile in Chromium.
- Author-reported live tests (30 December 2026): HTTPS deployment; engine download; Italian transcription on Windows desktop and Android; Android Chrome installation; direct WhatsApp sharing to the installed PWA. Samsung Internet installation reported "download failed"; Chrome worked.
- Author-reported server test: the WASM asset is served with `application/wasm` and an empty POST to the share endpoint receives HTTP 405. This does not establish that no audio bytes could reach the network.

## Pending before broader release

- Run `python3 scripts/prepare-engine.py --check` against the actual installed WASM and both models.
- Verify full offline flow in airplane mode after setup (including cold reopen and WhatsApp sharing).
- Inspect traffic during normal sharing and failure cases with a missing/uncontrolled Service Worker; use non-sensitive test audio.
- Test multiple Android devices, multiple-file sharing, malformed or excessive files, expired inbox entries, cache eviction and PWA updates.
- Test manual import on iOS Safari and other browsers, including codec and memory limits.
- Check recognition accuracy on a varied set of Italian voice messages.
- Confirm removal/reset of local data, accessibility and update behavior.
- Review exact third-party licenses and Git history before making the repository public.

## Existing smoke test

`tests/smoke.py` is an optional Playwright/Chromium development smoke test. It assumes the engine has **not** been prepared and uses port 8765. Start `python3 scripts/serve.py --port 8765`, then run `python3 tests/smoke.py` in a separate terminal with Playwright and Chromium available. It expects Chromium at `/usr/bin/chromium`; adapt that path for other systems. It tests the missing-engine error and simulates a local share POST offline. The original creation environment blocked localhost browser navigation, so the complete automated smoke test has not been validated. It writes screenshots outside the repository directory. Use a disposable checkout without prepared engine assets.

No independent security audit or broad production readiness claim is made.

## Engine installer unit tests

Run `python3 tests/test_prepare_engine.py`. These tests use synthetic assets and mocked downloads to check revision pinning, hash verification, offline checks and preservation of existing files after a failed download. They do not execute the real ASR model or contact upstream.
