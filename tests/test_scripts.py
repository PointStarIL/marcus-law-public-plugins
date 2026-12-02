"""Offline tests for the ivrit-transcribe scripts. RunPod is mocked; no network or key needed.

Run: python3 -m unittest discover -s tests
"""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parents[1] / "plugins" / "ivrit-transcribe" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import _common  # noqa: E402
import setup  # noqa: E402
import transcribe  # noqa: E402

# Shape of /status output from the worker (return_aggregate_stream with streaming=False).
WORKER_OUTPUT = [{"result": [
    [{"type": "progress", "data": {"phase": "transcription"}}],
    [{"type": "segments", "data": [{"text": "שלום, מדבר חיים.", "start": 0.0, "end": 2.0, "speakers": ["SPEAKER_01"]}]},
     {"type": "segments", "data": [{"text": "כן, אני שומעת.", "start": 2.5, "end": 4.0, "speakers": ["SPEAKER_00"]}]}],
    [{"type": "segments", "data": [{"text": "יופי.", "start": 4.2, "end": 5.0, "speakers": ["SPEAKER_00"]}]}],
]}]


class TestOutputParsing(unittest.TestCase):
    def test_collect_segments_any_nesting(self):
        segs = transcribe.collect_segments(WORKER_OUTPUT)
        self.assertEqual([s["text"] for s in segs], ["שלום, מדבר חיים.", "כן, אני שומעת.", "יופי."])

    def test_worker_error_is_reported(self):
        with self.assertRaises(SystemExit):
            transcribe.collect_segments([{"error": "Model not provided."}])

    def test_text_merges_consecutive_speaker_and_numbers_by_appearance(self):
        txt = transcribe.to_text(transcribe.collect_segments(WORKER_OUTPUT))
        self.assertEqual(txt, "[00:00:00] דובר 1: שלום, מדבר חיים.\n\n[00:00:02] דובר 2: כן, אני שומעת. יופי.\n")

    def test_srt_timestamps(self):
        srt = transcribe.to_srt(transcribe.collect_segments(WORKER_OUTPUT))
        self.assertIn("00:00:02,500 --> 00:00:04,000", srt)

    def test_no_diarization_has_no_labels(self):
        txt = transcribe.to_text([{"text": "בדיקה", "start": 3661.0, "end": 3662.0}])
        self.assertEqual(txt, "[01:01:01] בדיקה\n")


class TestSubmitPayload(unittest.TestCase):
    def test_payload_matches_worker_contract(self):
        cfg = {"api_key": "k", "endpoint_id": "ep1"}
        with tempfile.NamedTemporaryFile(suffix=".ogg", delete=False) as f:
            f.write(b"abc")
        try:
            with mock.patch.object(transcribe, "request", return_value={"id": "job1"}) as req:
                self.assertEqual(transcribe.submit(cfg, Path(f.name), "m", True, 2), "job1")
            method, url, key, payload = req.call_args.args[:4]
            self.assertEqual((method, url), ("POST", "https://api.runpod.ai/v2/ep1/run"))
            inp = payload["input"]
            self.assertEqual(inp["engine"], "stable-whisper")
            self.assertFalse(inp["streaming"])
            self.assertEqual(inp["transcribe_args"]["blob"], "YWJj")
            self.assertEqual(inp["transcribe_args"]["diarization_args"], {"min_speakers": 2, "max_speakers": 2})
        finally:
            os.unlink(f.name)

    def test_without_diarize_uses_faster_whisper(self):
        cfg = {"api_key": "k", "endpoint_id": "ep1"}
        with tempfile.NamedTemporaryFile(delete=False) as f:
            f.write(b"x")
        try:
            with mock.patch.object(transcribe, "request", return_value={"id": "j"}) as req:
                transcribe.submit(cfg, Path(f.name), "m", False, 2)
            inp = req.call_args.args[3]["input"]
            self.assertEqual(inp["engine"], "faster-whisper")
            self.assertNotIn("diarization_args", inp["transcribe_args"])
        finally:
            os.unlink(f.name)


@unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg not installed")
class TestEndToEndWithMockedRunPod(unittest.TestCase):
    def test_long_recording_is_chunked_and_offsets_applied(self):
        with tempfile.TemporaryDirectory() as tmp:
            wav = Path(tmp) / "הקלטה.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "sine=frequency=300:duration=5",
                            str(wav)], check=True)
            calls = []

            def fake_request(method, url, key, payload=None, timeout=0):
                calls.append((method, url))
                if url.endswith("/run"):
                    return {"id": f"job{len(calls)}"}
                return {"status": "COMPLETED", "output": copy.deepcopy(WORKER_OUTPUT)}

            cfg = {"api_key": "k", "endpoint_id": "ep"}
            argv = ["transcribe.py", str(wav), "--speakers", "2"]
            with mock.patch.object(transcribe, "CHUNK_SECONDS", 3), \
                 mock.patch.object(transcribe, "request", side_effect=fake_request), \
                 mock.patch.object(transcribe, "load_config", return_value=cfg), \
                 mock.patch.object(sys, "argv", argv):
                transcribe.main()

            self.assertEqual(sum(1 for m, u in calls if u.endswith("/run")), 2)
            segs = json.loads((Path(tmp) / "הקלטה.transcript.json").read_text(encoding="utf-8"))
            self.assertEqual(len(segs), 6)
            self.assertAlmostEqual(segs[3]["start"], 3.0)  # second chunk shifted by 3 s
            self.assertTrue(segs[3]["speakers"][0].endswith("#chunk2"))
            txt = (Path(tmp) / "הקלטה.transcript.txt").read_text(encoding="utf-8")
            self.assertIn("דובר 4", txt)
            self.assertTrue((Path(tmp) / "הקלטה.transcript.srt").exists())


class TestSetup(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cfg_patch = mock.patch.object(_common, "config_dir", return_value=Path(self.tmp.name))
        self.cfg_patch.start()
        os.environ.pop("RUNPOD_API_KEY", None)
        os.environ.pop("IVRIT_ENDPOINT_ID", None)

    def tearDown(self):
        self.cfg_patch.stop()
        self.tmp.cleanup()

    def run_setup(self, responses, argv=("setup.py", "--api-key-stdin"), key="rpa_TESTKEY1234"):
        calls = []

        def fake_request(method, url, k, payload=None, timeout=0):
            calls.append((method, url, payload))
            return responses[(method, url.rsplit("/v2", 1)[1])]

        with mock.patch.object(setup, "request", side_effect=fake_request), \
             mock.patch.object(sys, "argv", list(argv)), \
             mock.patch.object(sys, "stdin", mock.Mock(readline=lambda: key + "\n", isatty=lambda: False)):
            setup.main()
        return calls

    def test_creates_endpoint_when_missing(self):
        calls = self.run_setup({
            ("GET", "/serverless"): {"endpoints": [{"id": "other", "name": "something-else"}]},
            ("POST", "/serverless"): {"id": "newep", "name": "ivrit-transcribe", "image": _common.WORKER_IMAGE},
        })
        post = [c for c in calls if c[0] == "POST"][0][2]
        self.assertEqual(post["workers"], {"min": 0, "max": 1, "idleTimeout": 60})
        self.assertEqual(post["image"], _common.WORKER_IMAGE)
        self.assertEqual(post["flashboot"], "FLASHBOOT")
        saved = json.loads(_common.config_path().read_text())
        self.assertEqual(saved, {"api_key": "rpa_TESTKEY1234", "endpoint_id": "newep"})

    def test_existing_endpoint_is_patched_when_image_old_and_max_zero(self):
        calls = self.run_setup({
            ("GET", "/serverless"): {"endpoints": [{"id": "ep9", "name": "ivrit-transcribe",
                                                    "image": "old:1", "workers": {"max": 0}}]},
            ("PATCH", "/serverless/ep9"): {"id": "ep9"},
        })
        patch = [c for c in calls if c[0] == "PATCH"][0][2]
        self.assertEqual(patch, {"image": _common.WORKER_IMAGE, "workers": {"max": 1}})

    def test_up_to_date_endpoint_is_left_alone(self):
        calls = self.run_setup({
            ("GET", "/serverless"): [{"id": "ep9", "name": "ivrit-transcribe",
                                      "image": _common.WORKER_IMAGE, "workers": {"max": 1}}],
        })
        self.assertEqual([c[0] for c in calls], ["GET"])

    def test_restricted_key_gets_clear_message(self):
        def raise_403(*a, **k):
            if a[0] == "GET":
                return {"endpoints": []}
            raise _common.RunPodError(403, "forbidden")

        with mock.patch.object(setup, "request", side_effect=raise_403), \
             mock.patch.object(sys, "argv", ["setup.py", "--api-key-stdin"]), \
             mock.patch.object(sys, "stdin", mock.Mock(readline=lambda: "k\n", isatty=lambda: False)), \
             mock.patch("sys.stderr") as err:
            with self.assertRaises(SystemExit):
                setup.main()
        self.assertIn("All", "".join(str(c) for c in err.write.call_args_list))

    def test_key_never_printed(self):
        with mock.patch("sys.stdout") as out:
            self.run_setup({
                ("GET", "/serverless"): {"endpoints": []},
                ("POST", "/serverless"): {"id": "e", "image": _common.WORKER_IMAGE},
            })
        printed = "".join(str(c) for c in out.write.call_args_list)
        self.assertNotIn("rpa_TESTKEY1234", printed)

    def test_env_vars_override_file(self):
        _common.save_config({"api_key": "file", "endpoint_id": "fileep"})
        with mock.patch.dict(os.environ, {"RUNPOD_API_KEY": "envkey"}):
            self.assertEqual(_common.load_config(), {"api_key": "envkey", "endpoint_id": "fileep"})


if __name__ == "__main__":
    unittest.main()
