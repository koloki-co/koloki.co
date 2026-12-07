# SPDX-FileCopyrightText: 2026 Marcus Baw and Koloki Ltd
# SPDX-License-Identifier: MIT
"""Check forum links against a built site, without contacting a Discourse forum."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import unittest

from playwright.sync_api import expect, sync_playwright


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


class ForumLinksTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        site = Path(__file__).resolve().parents[1] / "site"
        if not (site / "index.html").is_file():
            raise RuntimeError("Build the site with Zensical before running this test.")
        server = ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=site))
        Thread(target=server.serve_forever, daemon=True).start()
        cls.addClassCleanup(server.server_close)
        cls.addClassCleanup(server.shutdown)
        cls.origin = f"http://127.0.0.1:{server.server_port}"
        playwright = cls.enterClassContext(sync_playwright())
        cls.browser = playwright.chromium.launch()
        cls.addClassCleanup(cls.browser.close)

    def site_page(self, path="/make-a-category-private-to-a-group/", **options):
        page = self.browser.new_page(**options)
        self.addCleanup(page.close)
        page.route("**/*", lambda route: route.continue_() if route.request.url.startswith(self.origin + "/") else route.abort())
        page.goto(self.origin + path)
        return page

    def test_save_change_and_clear_across_pages(self):
        page = self.site_page()
        more = page.locator(".pd-forum summary")
        field = page.get_by_role("textbox", name="Forum URL")
        groups = page.get_by_role("link", name="/g on your forum", exact=True)
        meta = page.get_by_role("link", name="Create a group", exact=True)
        fixed_url = meta.get_attribute("href")
        expect(groups).to_have_count(0)
        more.click()
        field.fill("https://community.example.com/forum/")
        field.press("Enter")
        expect(groups).to_have_attribute("href", "https://community.example.com/forum/g")
        expect(meta).to_have_attribute("href", fixed_url)
        expect(groups.locator("code")).to_have_css("color", "rgb(130, 54, 34)")
        expect(groups).to_have_css("text-decoration-style", "dashed")
        expect(more).to_be_focused()

        page.goto(self.origin + "/how-discourse-ai-fits-together/")
        llms = page.get_by_role("link", name="/admin/plugins/discourse-ai/ai-llms on your forum", exact=True)
        expect(llms).to_have_attribute("href", "https://community.example.com/forum/admin/plugins/discourse-ai/ai-llms")
        more.click()
        field.fill("http://localhost:3000")
        field.press("Enter")
        expect(llms).to_have_attribute("href", "http://localhost:3000/admin/plugins/discourse-ai/ai-llms")
        more.click()
        page.get_by_role("button", name="Clear forum").click()
        page.reload()
        expect(llms).to_have_count(0)
        expect(page.locator("code[data-forum-path]").get_by_text("/admin/plugins/discourse-ai/ai-llms", exact=True)).to_be_visible()

    def test_rejects_unsupported_urls(self):
        page = self.site_page()
        page.locator(".pd-forum summary").click()
        field = page.get_by_role("textbox", name="Forum URL")
        for value in ("example.com", "javascript:alert(1)", "https://a:b@example.com", "https://example.com/?token=value", "https://example.com/#section"):
            with self.subTest(value=value):
                field.fill(value)
                field.press("Enter")
                expect(field).to_have_attribute("aria-invalid", "true")
                expect(page.locator(".pd-forum-link")).to_have_count(0)

    def test_copyable_paths_without_javascript(self):
        page = self.site_page(java_script_enabled=False)
        expect(page.locator('code[data-forum-path]').get_by_text('/g', exact=True)).to_be_visible()
        expect(page.locator(".pd-forum-link")).to_have_count(0)
        expect(page.get_by_role("link", name="Create a group", exact=True)).to_be_visible()
