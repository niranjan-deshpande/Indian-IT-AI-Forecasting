"""Offline tests for coder.py. No network: the HTTP call is replaced by a fake.

  python3 delegable_share/scripts/test_coder.py
"""
import io
import json
import pathlib
import sys
import tempfile
import unittest
import urllib.error

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import coder  # noqa: E402


def fake_response(content, cost=0.01, model="m/x", provider="P"):
    return {"id": "gen-1", "model": model, "provider": provider,
            "choices": [{"message": {"content": content}}],
            "usage": {"prompt_tokens": 100, "completion_tokens": 50, "cost": cost,
                      "completion_tokens_details": {"reasoning_tokens": 20}}}


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self._saved = (coder.LEDGER, coder.CACHE, coder.PROJECT_CAP_USD, coder._post)
        coder.LEDGER = self.tmp / "ledger.jsonl"
        coder.CACHE = self.tmp / "cache"
        coder._TOTALS.clear()
        coder._INFLIGHT.update(n=0, est=0.02)
        self.sent = []

    def tearDown(self):
        coder.LEDGER, coder.CACHE, coder.PROJECT_CAP_USD, coder._post = self._saved
        coder._TOTALS.clear()

    def replies(self, *contents, cost=0.01):
        it = iter(contents)

        def post(payload, timeout):
            self.sent.append(payload)
            c = next(it)
            if isinstance(c, Exception):
                raise c
            return fake_response(c, cost=cost)
        coder._post = post


MSG = [{"role": "user", "content": "estimate"}]
OK = lambda p: [] if "estimate_min" in p else ["missing estimate_min"]  # noqa: E731


class TestCoder(Base):
    def test_cache_makes_second_call_free(self):
        self.replies('{"estimate_min": 30}')
        r1 = coder.call("m/x", MSG, run="r", purpose="t", validate=OK)
        r2 = coder.call("m/x", MSG, run="r", purpose="t", validate=OK)
        self.assertTrue(r1["ok"] and r2["ok"] and r2["cached"])
        self.assertEqual(len(self.sent), 1)
        self.assertAlmostEqual(coder.spent(), 0.01)

    def test_new_prompt_or_params_is_a_new_call(self):
        self.replies('{"estimate_min": 1}', '{"estimate_min": 2}', '{"estimate_min": 3}')
        coder.call("m/x", MSG, run="r", purpose="t")
        coder.call("m/x", [{"role": "user", "content": "other"}], run="r", purpose="t")
        coder.call("m/x", MSG, run="r", purpose="t", params={"max_tokens": 10})
        self.assertEqual(len(self.sent), 3)

    def test_invalid_reply_is_resampled_and_every_try_is_logged(self):
        self.replies("not json at all", '{"other": 1}', '{"estimate_min": 5}')
        r = coder.call("m/x", MSG, run="r", purpose="t", validate=OK)
        self.assertTrue(r["ok"])
        self.assertEqual(r["tries"], 3)
        self.assertAlmostEqual(r["usd"], 0.03)
        self.assertEqual(len(coder.LEDGER.read_text().splitlines()), 3)

    def test_failure_after_max_tries_is_not_cached(self):
        self.replies('{"x": 1}', '{"x": 1}', '{"estimate_min": 5}')
        r = coder.call("m/x", MSG, run="r", purpose="t", validate=OK, max_tries=2)
        self.assertFalse(r["ok"])
        self.assertFalse(any(coder.CACHE.rglob("*.json")))
        r = coder.call("m/x", MSG, run="r", purpose="t", validate=OK, max_tries=2)
        self.assertTrue(r["ok"])  # retried on the next run rather than served from cache

    def test_json_in_code_fence_or_prose(self):
        self.assertEqual(coder.parse_json('```json\n{"a": 1}\n```'), {"a": 1})
        self.assertEqual(coder.parse_json('Here it is: {"a": {"b": 2}} done'), {"a": {"b": 2}})

    def test_project_cap_refuses_call(self):
        coder.PROJECT_CAP_USD = 0.05
        self.replies(*['{"estimate_min": 1}'] * 10, cost=0.02)
        with self.assertRaises(coder.CapReached):
            for i in range(10):
                coder.call("m/x", [{"role": "user", "content": str(i)}], run="r", purpose="t")
        self.assertLessEqual(coder.spent(), 0.05)

    def test_run_cap_persists_across_restarts(self):
        self.replies(*['{"estimate_min": 1}'] * 10, cost=0.02)
        reqs = [{"request_id": str(i), "messages": [{"role": "user", "content": str(i)}]} for i in range(10)]
        rows = coder.run_requests(reqs, model="m/x", run="r", prompt_version="v", run_cap_usd=0.07, workers=1)
        n_done = sum(r["ok"] for r in rows)
        self.assertTrue(0 < n_done < 10)
        self.assertTrue(any("cap" in p for r in rows for p in r["problems"]))
        coder._TOTALS.clear()  # simulate a new process: totals reloaded from the ledger file
        self.assertAlmostEqual(coder.spent("r"), 0.02 * n_done)
        rows2 = coder.run_requests(reqs, model="m/x", run="r", prompt_version="v", run_cap_usd=0.07, workers=1)
        self.assertEqual(sum(r["ok"] for r in rows2), n_done)  # nothing new: the cap still binds
        self.assertEqual(sum(bool(r.get("cached")) for r in rows2), n_done)

    def test_rows_carry_provenance(self):
        self.replies('{"estimate_min": 9}')
        out = self.tmp / "rows.jsonl"
        rows = coder.run_requests([{"request_id": "A", "messages": MSG, "meta": {"benchmark": "b"}}],
                                  model="m/x", run="r", prompt_version="bt_vE",
                                  params={"max_tokens": 99}, validate=OK, out=out)
        r = rows[0]
        for k in ("run", "prompt_version", "model", "model_returned", "provider", "params", "usd",
                  "benchmark", "parsed", "time"):
            self.assertIn(k, r)
        self.assertEqual(json.loads(out.read_text().splitlines()[0])["request_id"], "A")
        self.assertEqual(self.sent[0]["provider"], coder.DEFAULT_PROVIDER)
        self.assertEqual(self.sent[0]["response_format"], {"type": "json_object"})

    def test_replicate_is_a_separate_call(self):
        self.replies('{"estimate_min": 1}', '{"estimate_min": 2}')
        r0 = coder.call("m/x", MSG, run="r", purpose="t")
        r1 = coder.call("m/x", MSG, run="r", purpose="t", replicate=1)
        self.assertFalse(r1["cached"])
        self.assertEqual((r0["parsed"]["estimate_min"], r1["parsed"]["estimate_min"]), (1, 2))
        self.assertNotIn("_replicate", json.dumps(self.sent))

    def test_banned_models(self):
        for m in ("anthropic/claude-fable-5.2", "openai/gpt-6-astra"):
            with self.assertRaises(ValueError):
                coder.call(m, MSG, run="r", purpose="t")

    def test_hard_http_error_is_not_retried(self):
        self.replies(urllib.error.HTTPError("u", 400, "bad", {}, io.BytesIO(b"bad request")))
        r = coder.call("m/x", MSG, run="r", purpose="t")
        self.assertFalse(r["ok"])
        self.assertEqual(len(self.sent), 1)
        self.assertIn("HTTP 400", r["problems"][0])


if __name__ == "__main__":
    unittest.main(verbosity=1)
