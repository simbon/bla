# bla. — Meno bla bla. Più vita.

**Life is too short for long voice messages.**

An experimental, privacy-first Progressive Web App (PWA) for transcribing voice messages on your own device. Built with ChatGPT (GPT-6.2) as an exercise in AI-assisted software development and powered by Telegram's [TinyASR](https://github.com/dkaraush/tinyasr).

**[Try bla.](https://bla.simonebonini.io)** · Early alpha · Italian UI and recognition

## What it does

- Transcribes imported audio in the browser, without a remote speech recognition API.
- Receives shared audio from WhatsApp through the Android Chrome PWA share target on compatible devices.
- Supports multiple files, copying or sharing the resulting text, and a resettable local counter of audio duration transcribed.
- Designed for offline use after initial setup; no account, ads, analytics or remote transcript database.

### Try it on Android

Open the HTTPS site in Chrome, prepare the model and install the app. Once the service worker controls the app, share a downloaded voice message from WhatsApp to **bla.**. For the strongest privacy protection, do this in airplane mode after setup or use manual file import (see Privacy below). Direct sharing has been tested on the author's Android device with Chrome. Samsung Internet installation failed in testing. iOS does not support this PWA share-target flow; manual import compatibility on iOS remains untested.

## Under the hood

Vanilla HTML, CSS and JavaScript; no npm runtime dependencies or build step. TinyASR (Rust, WASM API 10, single thread) uses a 4-bit quantized Zipformer model and Silero VAD. The selected language pack supports English, Spanish, Italian and Portuguese; this app currently requests Italian (`it`). The three engine assets total about 35 MB (33.4 MiB). The browser downloads them from the app's own origin. Audio is decoded with Web Audio and resampled to mono PCM at 16 kHz, then sent to a Web Worker for local inference. A Service Worker handles the application shell and shared-file intake. The static server does not run inference.

```text
Static HTTPS server -> app + engine assets -> user's browser

WhatsApp / file picker -> local audio decoding -> TinyASR WASM worker
                                                -> transcript in memory
```

## Run locally

Requirements: Python 3 and a modern browser. Node.js is optional for syntax checks.

```sh
python3 scripts/prepare-engine.py
python3 scripts/prepare-engine.py --check
python3 scripts/serve.py
```

Open <http://localhost:8000>, choose **Inizia**, then import an audio file. On Windows, use `python` instead of `python3` if needed. The preparation script downloads missing or invalid engine assets from the pinned upstream commit, verifies their SHA-256, size and format against `public/assets/engine/lock.json`, and preserves valid local assets. `--check` only verifies local files and does not access the network. The lock is not automatically regenerated. Hashes provide integrity relative to the committed lock, not an upstream signature. Without the engine, the UI reports an error instead of generating fake transcripts.

```sh
npm run check
```

See [TESTS.md](TESTS.md) for what has actually been tested.

## Deploy

Serve **only `public/`**, after preparing the engine, on an HTTPS static server. The local Python server binds to loopback and is for development only. Serve WASM as `application/wasm` and the manifest as `application/manifest+json`. Reject all uploads (especially POST to `share-inbox`), do not log or read their bodies, and do not route POST requests to a SPA fallback. Keep access logs disabled or minimal for this origin. Some static hosts have individual file size limits; the language model is about 30.7 MiB. Check the host before deploying. Preserve all third-party license notices in the deployed assets.

## Privacy and limitations

- The inference worker has no network calls. The model is cached locally; the UI has a same-origin Content Security Policy. The application does not implement tracking, remote AI APIs or transcript storage. Copying or sharing the result is an explicit user action; the receiving app may use cloud services.
- **Important share-target caveat:** the OS/browser creates a POST request to the app's share endpoint. The active Service Worker normally intercepts it locally. If the worker is absent or not controlling the request, the browser may attempt a network POST. A server rejection is a safeguard, not proof that no bytes were transmitted. Use airplane mode for sharing after setup, or manual import. A network-level audit of the sharing flow is still pending. Do not treat this alpha as audited or use it for sensitive material without assessing the risks.
- Shared files are temporarily held in local IndexedDB and removed atomically when retrieved. Unclaimed items expire after five minutes and are cleaned up on a later queue operation, not necessarily while the browser is closed. Transcripts are kept in memory during the session; no forensic erasure is promised. The duration counter is stored locally and can be reset. It measures audio duration, not actual net time saved.
- Audio decoding depends on browser codec support (especially OGG/Opus). Limits: 64 MiB per file, 30 minutes per file, up to 10 files per batch, and 128 MiB total for share-target intake. Long files may require significant RAM. Recognition can be inaccurate; Italian only is configured in this version.
- This project is an early alpha, not a production-ready or independently audited privacy product. It is not affiliated with WhatsApp, Meta or Telegram.

## Credits and licensing

The application code is offered under the [MIT license](LICENSE). Third-party engine files, model weights and any embedded dependencies are subject to their own terms; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The MIT license for this application does not relicense third-party assets. The upstream license and README have been checked at the pinned revision; a complete audit of embedded dependencies has not been performed.

- [TinyASR source](https://github.com/dkaraush/tinyasr)
- [Telegram's model collection](https://huggingface.co/TelegramMessenger/TinyASR)
- [Silero VAD](https://github.com/snakers4/silero-vad)
- [WebAssembly](https://webassembly.org/)
- [Web Share Target API](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/share_target)
