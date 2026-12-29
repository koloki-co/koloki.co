# SPDX-FileCopyrightText: 2026 Marcus Baw and Koloki Ltd
# SPDX-License-Identifier: MIT
import unittest
from unittest.mock import call, patch

from authoring import demo


class DemoTest(unittest.TestCase):
    def test_url_requires_a_demo_path(self):
        self.assertEqual(demo.demo_url("/categories"), "https://demo.koloki.co/categories")
        for path in ("https://example.test", "//example.test", "/\\example.test", "/\n/example.test"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                demo.demo_url(path)

    def test_origin_matches_exactly(self):
        self.assertTrue(demo.same_origin(demo.ORIGIN))
        for url in ("http://demo.koloki.co", "https://demo.koloki.co.example.test", "https://demo.koloki.co@example.test"):
            self.assertFalse(demo.same_origin(url))

    @patch("authoring.demo.dsc_json")
    def test_mismatched_alias_never_queries_version(self, dsc):
        dsc.return_value = [{"name": demo.FORUM, "baseurl": "https://example.test"}]
        with self.assertRaisesRegex(ValueError, "Configure dsc alias"):
            demo.demo_version()
        dsc.assert_called_once_with("list")

    @patch("authoring.demo.dsc_json")
    def test_version_queries_only_demo(self, dsc):
        dsc.side_effect = [
            [{"name": demo.FORUM, "baseurl": demo.ORIGIN}],
            {"discourse": demo.FORUM, "version": "2026.12.0-latest", "commit": "build"},
        ]
        self.assertEqual(demo.demo_version(), {"version": "2026.12.0-latest", "commit": "build"})
        self.assertEqual(dsc.call_args_list, [call("list"), call("version", demo.FORUM)])

    def test_fixture_accounts_cannot_switch_roles(self):
        demo.check_user({"username": "pd-member", "admin": False}, "member")
        demo.check_user({"username": "pd-admin", "admin": True}, "admin")
        for user, role in (
            ({"username": "pd-member", "admin": True}, "member"),
            ({"username": "pd-admin", "admin": False}, "admin"),
            ({"username": "pd-member"}, "non-member"),
        ):
            with self.subTest(user=user, role=role), self.assertRaises(ValueError):
                demo.check_user(user, role)
