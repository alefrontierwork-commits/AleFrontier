import unittest
import json
import os
import threading
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import router


class RouterContractTests(unittest.TestCase):
    def test_worker_result_dispatches_without_qwen_reentry(self):
        result = router.dispatch_worker_result({"request_id": "r1", "source": "PC_QWEN", "hop_count": 1, "next_route": "CODEX", "summary": "implement it"})
        self.assertEqual(result["route"], "CODEX")

    def test_worker_result_rejects_qwen_loop(self):
        result = router.dispatch_worker_result({"request_id": "r1", "source": "PC_QWEN", "hop_count": 1, "next_route": "QWEN", "summary": "again"})
        self.assertEqual(result["route"], "BLOCK")
        self.assertEqual(result["reason"], "INVALID_NEXT_ROUTE")

    def test_analyze_rejects_worker_origin(self):
        result = router.analyze_job("AI automation", source="PC_QWEN", hop_count=1)
        self.assertEqual(result["reason"], "INVALID_ANALYZE_ORIGIN")

    @patch("router.call_qwen_gateway")
    def test_qwen_route_has_trace_and_is_single_hop(self, gateway):
        gateway.return_value = {"route": "CODEX"}
        result = router.analyze_job("We need AI for internal operations", request_id="trace-1")
        self.assertEqual(result["route"], "QWEN")
        self.assertEqual(result["request_id"], "trace-1")
        self.assertEqual(result["hop_count"], 0)

    def test_secret_never_calls_phi(self):
        with patch("router.call_phi_for_category") as phi:
            result = router.analyze_job("secret", "SECRET")
        self.assertEqual(result["route"], "BLOCK")
        phi.assert_not_called()

    def test_http_endpoints_require_token_and_dispatch_worker_result(self):
        old_token = os.environ.get("ROUTER_API_TOKEN")
        os.environ["ROUTER_API_TOKEN"] = "router-test-token"
        server = router.ThreadingHTTPServer(("127.0.0.1", 0), router.RouterHTTPHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        url = f"http://127.0.0.1:{server.server_port}/worker-result"
        payload = {"request_id": "http-1", "source": "PC_QWEN", "hop_count": 1, "next_route": "DEEP_ANALYSIS", "summary": "review requirements"}
        try:
            with self.assertRaises(HTTPError) as unauthenticated:
                urlopen(Request(url, data=json.dumps(payload).encode(), method="POST"))
            self.assertEqual(unauthenticated.exception.code, 401)
            request = Request(url, data=json.dumps(payload).encode(), headers={"Authorization": "Bearer router-test-token"}, method="POST")
            with urlopen(request) as response:
                result = json.loads(response.read().decode())
            self.assertEqual(result["route"], "DEEP_ANALYSIS")
        finally:
            server.shutdown(); server.server_close(); thread.join()
            if old_token is None:
                os.environ.pop("ROUTER_API_TOKEN", None)
            else:
                os.environ["ROUTER_API_TOKEN"] = old_token


if __name__ == "__main__":
    unittest.main()
