# SPDX-FileCopyrightText: 2026 Marcus Baw and Koloki Ltd
# SPDX-License-Identifier: MIT
"""Check forum links against a built site, without contacting a Discourse forum."""

from playwright.sync_api import expect

from tests.site_preview import SiteTest


class ForumLinksTest(SiteTest):
    guide = "/make-a-category-private-to-a-group/"

    def test_save_change_and_clear_across_pages(self):
        page = self.site_page(self.guide)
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
        expect(groups).to_have_attribute("target", "_blank")
        expect(meta).to_have_attribute("href", fixed_url)
        self.assertIsNone(meta.get_attribute("target"))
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
        expect(llms).to_have_attribute("target", "_blank")
        more.click()
        page.get_by_role("button", name="Clear forum").click()
        page.reload()
        expect(llms).to_have_count(0)
        expect(page.locator("code[data-forum-path]").get_by_text("/admin/plugins/discourse-ai/ai-llms", exact=True)).to_be_visible()

    def test_forum_link_keeps_the_guide_open_at_the_same_step(self):
        page = self.site_page(self.guide + "#create-the-category")
        forum = self.origin + "/forum"
        destination = forum + "/categories"
        page.context.route(destination, lambda route: route.fulfill(content_type="text/html", body="Categories"))
        page.locator(".pd-forum summary").click()
        field = page.get_by_role("textbox", name="Forum URL")
        field.fill(forum)
        field.press("Enter")

        link = page.get_by_role("link", name="/categories on your forum", exact=True)
        link.evaluate("el => el.scrollIntoView({block: 'center', behavior: 'instant'})")
        position = page.evaluate("scrollY")
        self.assertGreater(position, 0)
        with page.context.expect_page(timeout=5000) as opened:
            link.click()
        tab = opened.value
        expect(tab).to_have_url(destination)
        self.assertTrue(tab.evaluate("window.opener === null"))
        self.assertEqual(tab.evaluate("document.referrer"), "")
        tab.close()
        expect(page).to_have_url(self.origin + self.guide + "#create-the-category")
        self.assertEqual(page.evaluate("scrollY"), position)

    def test_rejects_unsupported_urls(self):
        page = self.site_page(self.guide)
        page.locator(".pd-forum summary").click()
        field = page.get_by_role("textbox", name="Forum URL")
        for value in ("example.com", "javascript:alert(1)", "https://a:b@example.com", "https://example.com/?token=value", "https://example.com/#section"):
            with self.subTest(value=value):
                field.fill(value)
                field.press("Enter")
                expect(field).to_have_attribute("aria-invalid", "true")
                expect(page.locator(".pd-forum-link")).to_have_count(0)

    def test_copyable_paths_without_javascript(self):
        page = self.site_page(self.guide, java_script_enabled=False)
        expect(page.locator('code[data-forum-path]').get_by_text('/g', exact=True)).to_be_visible()
        expect(page.locator(".pd-forum-link")).to_have_count(0)
        expect(page.get_by_role("link", name="Create a group", exact=True)).to_be_visible()
