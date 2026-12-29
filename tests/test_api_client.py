import json
import unittest
from unittest.mock import patch

import api_client


class _FakeResponse:
    def __init__(self, status_code, payload=None, json_error=None):
        self.status_code = status_code
        self._payload = payload
        self._json_error = json_error

    def json(self):
        if self._json_error is not None:
            raise self._json_error
        return self._payload


class ApiClientParseJsonTests(unittest.TestCase):
    def setUp(self):
        api_client.set_token(None)

    def tearDown(self):
        api_client.set_token(None)

    def test_register_invalid_json_raises_api_error_not_value_error(self):
        bad = _FakeResponse(201, json_error=json.JSONDecodeError("bad", "<html>", 0))
        with patch.object(api_client.requests, "request", return_value=bad):
            with self.assertRaises(api_client.ApiError):
                api_client.register("alice", "pw")

    def test_register_missing_user_id_and_success(self):
        missing = _FakeResponse(201, payload={"ok": True})
        with patch.object(api_client.requests, "request", return_value=missing):
            with self.assertRaises(api_client.ApiError):
                api_client.register("alice", "pw")

        good = _FakeResponse(201, payload={"user_id": 42})
        with patch.object(api_client.requests, "request", return_value=good):
            self.assertEqual(api_client.register("alice", "pw"), 42)

    def test_login_invalid_json_or_missing_token_raises_api_error(self):
        for resp in (
            _FakeResponse(200, json_error=ValueError("not json")),
            _FakeResponse(200, payload={}),
            _FakeResponse(200, payload=["unexpected"]),
        ):
            with self.subTest(resp=resp._payload):
                with patch.object(api_client.requests, "request", return_value=resp):
                    with self.assertRaises(api_client.ApiError):
                        api_client.login("alice", "pw")

        good = _FakeResponse(200, payload={"token": "tok123"})
        with patch.object(api_client.requests, "request", return_value=good):
            self.assertTrue(api_client.login("alice", "pw"))
            self.assertEqual(api_client.get_token(), "tok123")

    def test_fetch_exercises_guards_payload_without_clearing_cache(self):
        api_client._exercise_ids.update({"bench": 1})
        for resp in (
            _FakeResponse(200, json_error=ValueError("html")),
            _FakeResponse(200, payload={"not": "a list"}),
            _FakeResponse(200, payload=[{"name": "Squat"}]),
        ):
            with self.subTest(resp=resp._payload):
                with patch.object(api_client.requests, "request", return_value=resp):
                    with self.assertRaises(api_client.ApiError):
                        api_client._fetch_exercises()
                self.assertEqual(api_client._exercise_ids, {"bench": 1})

        good = _FakeResponse(
            200, payload=[{"id": 7, "name": "Squat", "muscle_group": "legs"}]
        )
        with patch.object(api_client.requests, "request", return_value=good):
            rows = api_client._fetch_exercises()
        self.assertEqual(rows, [("squat", "legs")])
        self.assertEqual(api_client._exercise_ids, {"squat": 7})

    def test_prs_and_profile_endpoints_guard_json_and_keys(self):
        bad_json = _FakeResponse(200, json_error=ValueError("html"))
        bad_created = _FakeResponse(201, payload={"wrong": 1})

        with patch.object(api_client.requests, "request", return_value=bad_json):
            with self.assertRaises(api_client.ApiError):
                api_client.get_prs_by_muscle_group("legs")
            with self.assertRaises(api_client.ApiError):
                api_client.delete_prs_by_exercise(1)
            with self.assertRaises(api_client.ApiError):
                api_client.get_prs()
            with self.assertRaises(api_client.ApiError):
                api_client.get_me()

        with patch.object(api_client.requests, "request", return_value=bad_created):
            with self.assertRaises(api_client.ApiError):
                api_client.add_pr(1, 100, 5, "2026-01-01")

        with patch.object(
            api_client.requests, "request", return_value=_FakeResponse(200, payload=[])
        ):
            with self.assertRaises(api_client.ApiError):
                api_client.get_prs()
            with self.assertRaises(api_client.ApiError):
                api_client.get_me()

        with patch.object(
            api_client.requests,
            "request",
            return_value=_FakeResponse(200, payload=[{"name": "Squat"}]),
        ):
            with self.assertRaises(api_client.ApiError):
                api_client.get_prs_by_muscle_group("legs")

        with patch.object(
            api_client.requests,
            "request",
            return_value=_FakeResponse(200, payload={"deleted": 3}),
        ):
            self.assertEqual(api_client.delete_prs_by_exercise(1), 3)

        with patch.object(
            api_client.requests,
            "request",
            return_value=_FakeResponse(201, payload={"pr_id": 9}),
        ):
            self.assertEqual(api_client.add_pr(1, 100, 5, "2026-01-01"), 9)

        with patch.object(
            api_client.requests,
            "request",
            return_value=_FakeResponse(200, payload={"squat": {"weight": 100}}),
        ):
            self.assertEqual(api_client.get_prs(), {"squat": {"weight": 100}})

        with patch.object(
            api_client.requests,
            "request",
            return_value=_FakeResponse(200, payload={"preferred_language": "en"}),
        ):
            self.assertEqual(api_client.get_me(), {"preferred_language": "en"})


if __name__ == "__main__":
    unittest.main()
