# SPDX-FileCopyrightText: 2026 Marcus Baw and Koloki Ltd
# SPDX-License-Identifier: MIT
"""Serve a Zensical build on loopback and keep browser tests on that origin."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import unittest

from playwright.sync_api import sync_playwright


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


class SiteTest(unittest.TestCase):
    site = Path(__file__).resolve().parents[1] / "site"

    @classmethod
    def setUpClass(cls):
        if not (cls.site / "index.html").is_file():
            raise RuntimeError("Build the site with Zensical before running this test.")
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=cls.site))
        Thread(target=server.serve_forever, daemon=True).start()
        cls.addClassCleanup(server.server_close)
        cls.addClassCleanup(server.shutdown)
        cls.origin = f"http://127.0.0.1:{server.server_port}"
        playwright = cls.enterClassContext(sync_playwright())
        cls.browser = playwright.chromium.launch()
        cls.addClassCleanup(cls.browser.close)

    def site_page(self, path="/", **options):
        page = self.browser.new_page(reduced_motion="reduce", **options)
        self.addCleanup(page.close)
        page.route("**/*", lambda route: route.continue_() if route.request.url.startswith(self.origin + "/") else route.abort())
        page.goto(self.origin + path)
        return page
