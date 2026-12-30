# Third-party notices

The MIT license in the root applies to bla.'s own application code. It does not replace the licenses of external models, binaries or their dependencies.

## TinyASR

- Source: https://github.com/dkaraush/tinyasr
- Model collection: https://huggingface.co/TelegramMessenger/TinyASR
- Pinned source revision: `c2e03f26442ab2e4b9e14c3919a85eede2f86d84`
- Assets: `tinyasr.wasm`, `en-es-it-pt.tzf.gz` (downloaded unmodified from the pinned source).
- License: Apache License 2.0, according to the accompanying upstream license in [public/assets/engine/TinyASR-LICENSE.txt](public/assets/engine/TinyASR-LICENSE.txt) and the LICENSE and README at the pinned upstream revision.
- Integrity: [public/assets/engine/lock.json](public/assets/engine/lock.json).

## Silero VAD

- Source: https://github.com/snakers4/silero-vad
- Asset: `silero_vad.onnx.gz`, obtained from the pinned TinyASR repository, not independently built by bla.
- Original project license: MIT, Copyright (c) 2020-present Silero Team. See [public/assets/engine/Silero-VAD-LICENSE.txt](public/assets/engine/Silero-VAD-LICENSE.txt) and https://github.com/snakers4/silero-vad/blob/master/LICENSE.

## Training data and upstream credits

TinyASR's upstream README states that its models were trained primarily on [YODAS v3](https://huggingface.co/datasets/espnet/yodas3) (ESPnet, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)), a corpus of Creative Commons-licensed YouTube audio. See the dataset card for per-source attribution. This dataset is not distributed by bla.

The upstream README also credits [kotib.ai](https://kotib.ai/) for collaboration on the Uzbek model, including dataset collection and benchmarking. bla. does not use or distribute that model.

## Release verification

The LICENSE and README of the pinned TinyASR revision were retrieved and checked on 30 December 2026. They declare Apache 2.0 for TinyASR and its model files and identify Silero VAD as MIT-licensed. The upstream Git tree search returned LICENSE and no additional filenames matching LICENSE, NOTICE, COPYING or COPYRIGHT. This is not a complete audit of dependencies embedded in the WASM binary or of third-party rights; any additional applicable notices must be preserved.
