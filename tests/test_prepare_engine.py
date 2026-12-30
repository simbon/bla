"""Offline unit tests for the pinned engine installer (no real downloads)."""
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'prepare-engine.py'
spec = importlib.util.spec_from_file_location('prepare_engine', SCRIPT)
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)


class PrepareEngineTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dest = Path(self.tmp.name)
        self.lock = self.dest / 'lock.json'
        self.revision = 'a' * 40
        self.base = f'https://raw.githubusercontent.com/dkaraush/tinyasr/{self.revision}/'
        self.data = {name: (b'\x00asm' if name.endswith('.wasm') else b'\x1f\x8b') + name.encode() for name in engine.ITEMS}
        self.lock.write_text(json.dumps({'revision': self.revision, 'source': self.base, 'files': [
            {'name': name, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
            for name, data in self.data.items()]}))
        (self.dest / 'TinyASR-LICENSE.txt').write_text('test fixture')
        self.addCleanup(patch.stopall)
        patch.object(engine, 'DEST', self.dest).start()
        patch.object(engine, 'LOCK', self.lock).start()

    def run_main(self, args=()):
        with patch('sys.argv', ['prepare-engine.py', *args]):
            engine.main()

    def response(self, url, timeout):
        name = url.rsplit('/', 1)[-1]
        self.assertEqual(url, self.base + engine.ITEMS[name])
        return io.BytesIO(self.data[name])

    def test_pinned_download_then_offline_check(self):
        original = self.lock.read_bytes()
        with patch.object(engine.urllib.request, 'urlopen', side_effect=self.response) as fetch:
            self.run_main()
            self.assertEqual(fetch.call_count, 3)
            self.run_main(['--check'])
            self.run_main()
            self.assertEqual(fetch.call_count, 3)
        self.assertEqual(self.lock.read_bytes(), original)

    def test_bad_hash_leaves_existing_assets_untouched(self):
        name = 'tinyasr.wasm'
        (self.dest / name).write_bytes(b'old')
        def invalid_response(url, timeout):
            if url.endswith('silero_vad.onnx.gz'):
                return io.BytesIO(b'\x1f\x8bwrong')
            return self.response(url, timeout)
        with patch.object(engine.urllib.request, 'urlopen', side_effect=invalid_response):
            with self.assertRaisesRegex(ValueError, 'mismatch'):
                self.run_main()
        self.assertEqual((self.dest / name).read_bytes(), b'old')
        self.assertFalse((self.dest / 'en-es-it-pt.tzf.gz').exists())

    def test_check_missing_does_not_download(self):
        with patch.object(engine.urllib.request, 'urlopen') as fetch:
            with self.assertRaisesRegex(ValueError, 'Missing or invalid'):
                self.run_main(['--check'])
            fetch.assert_not_called()

    def test_different_revision_rejected(self):
        with self.assertRaisesRegex(ValueError, 'differs'):
            self.run_main(['--revision', 'b' * 40])


if __name__ == '__main__':
    unittest.main()
