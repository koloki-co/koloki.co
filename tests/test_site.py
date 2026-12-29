# SPDX-FileCopyrightText: 2026 Marcus Baw and Koloki Ltd
# SPDX-License-Identifier: MIT
"""Check the published paths and the journeys between Koloki and its guide."""

from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

from playwright.sync_api import expect

from tests.site_preview import SiteTest


class CombinedSiteTest(SiteTest):
    guides = {
        "/groups-and-categories/",
        "/make-a-category-private-to-a-group/",
        "/pin-a-welcome-topic/",
        "/move-a-topic-to-another-category/",
        "/add-a-category-topic-template/",
        "/set-up-discourse-live-for-meetings/",
        "/how-discourse-ai-fits-together/",
    }

    def test_pages_output(self):
        self.assertEqual((self.site / "CNAME").read_text().strip(), "koloki.co")
        for name in (".private", ".github", "authoring", "roadmap.md", "spec", "tests"):
            self.assertFalse((self.site / name).exists(), name)

    def test_built_pages_and_local_destinations(self):
        paths = {
            "/" + f.relative_to(self.site).as_posix().removesuffix("index.html")
            for f in self.site.rglob("index.html")
        }
        self.assertTrue(self.guides <= paths, self.guides - paths)
        sitemap = ElementTree.parse(self.site / "sitemap.xml")
        self.assertEqual(
            {loc.text for loc in sitemap.findall(".//{*}loc")},
            {"https://koloki.co" + path for path in paths},
        )

        page = self.site_page(java_script_enabled=False, viewport={"width": 320, "height": 700})
        ids = {}
        links = []
        for path in sorted(paths | {"/404.html"}):
            with self.subTest(page=path):
                page.goto(self.origin + path)
                help_link = page.locator("footer").get_by_role("link", name="Contact us for help")
                expect(help_link).to_have_attribute("href", "mailto:info@koloki.co")
                expect(help_link).to_be_visible()
                if path in paths:
                    expect(page.locator('link[rel="canonical"]')).to_have_attribute("href", "https://koloki.co" + path)
                    expect(page.locator("main h1")).to_have_count(1)
                if path in self.guides:
                    article = page.locator("main article")
                    expect(article.locator(":scope > p").last).to_contain_text("Targets Discourse:")
                    expect(article).not_to_contain_text("Status:")
                    expect(article.locator('img[src$=".png"]:not(.pd-screenshot)')).to_have_count(0)
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                ids[path] = set(page.locator("[id]").evaluate_all("els => els.map(el => el.id)"))
                for href in page.locator("a[href]").evaluate_all("els => els.map(el => el.href)"):
                    if href.startswith(self.origin + "/"):
                        links.append((path, urlsplit(href)))
                assets = page.locator('img[src], script[src], link[rel="icon"], link[rel="stylesheet"]')
                for url in assets.evaluate_all("els => els.map(el => el.src || el.href)"):
                    self.assertTrue(url.startswith(self.origin + "/"), url)
                    self.assertTrue((self.site / unquote(urlsplit(url).path[1:])).is_file(), url)

        for path, target in links:
            with self.subTest(page=path, link=target.geturl()):
                self.assertIn(target.path, ids)
                if target.fragment:
                    self.assertIn(unquote(target.fragment), ids[target.path])
        self.assertTrue({"top", "consultancy", "opensource", "about", "testimonials", "trusted", "contact"} <= ids["/"])
        self.assertIn("enquire", ids["/discourse-hosting/"])

    def test_homepage_links_without_javascript(self):
        page = self.site_page(java_script_enabled=False, viewport={"width": 320, "height": 700})
        expect(page.get_by_role("link", name="Testimonials")).to_be_visible()
        page.get_by_role("link", name="Hosting for the NHS and non-profits").click()
        expect(page).to_have_url(self.origin + "/discourse-hosting/")
        page.get_by_role("link", name="how to make a category private to a group").click()
        expect(page).to_have_url(self.origin + "/make-a-category-private-to-a-group/")
        page.locator("footer").get_by_role("link", name="Koloki home").click()
        page.get_by_role("link", name="Read Practical Discourse, our free guide").click()
        expect(page).to_have_url(self.origin + "/practical-discourse/")

    def test_hosting_and_guide_journeys(self):
        for width, height in [(390, 844), (768, 1024), (1440, 900)]:
            with self.subTest(width=width):
                page = self.site_page(viewport={"width": width, "height": height})
                nav = page.get_by_role("navigation", name="Koloki")
                menu = nav.get_by_role("button", name="Menu")
                if width <= 768:
                    menu.click()
                    menu.press("Escape")
                    expect(menu).to_be_focused()
                    expect(menu).to_have_attribute("aria-expanded", "false")
                    menu.click()
                nav.get_by_role("link", name="Testimonials").click()
                expect(page.locator("#testimonials h2")).to_be_in_viewport()
                expect(page.locator("#testimonials .testimonial").first).to_be_visible()
                if width <= 768:
                    menu.click()
                nav.get_by_role("link", name="Hosting", exact=True).click()
                expect(page.locator(".hosting-price")).to_have_text("£5,000 a year plus VAT")
                page.get_by_role("link", name="Enquire about hosting").click()
                enquiry = page.locator("#enquire a")
                expect(enquiry).to_be_in_viewport()
                expect(enquiry).to_have_attribute("href", "mailto:info@koloki.co?subject=Hosted%20Discourse%20enquiry")
                nav.get_by_role("link", name="Practical Discourse").click()
                expect(page).to_have_url(self.origin + "/practical-discourse/")
                page.locator("article").get_by_role("link", name="Make a category private to a group").click()
                expect(page.locator("article")).to_contain_text("Targets Discourse:")
                page.locator(".pd-forum summary").click()
                expect(page.get_by_role("textbox", name="Forum URL")).to_be_in_viewport()
                page.keyboard.press("Escape")
                page.locator("footer").get_by_role("link", name="Koloki home").click()
                expect(page).to_have_url(self.origin + "/")

    def test_search_finds_a_walkthrough_and_the_hosting_offer(self):
        page = self.site_page("/practical-discourse/", viewport={"width": 390, "height": 844})
        for width, query, title, path in [
            (390, "pin a welcome topic", "Pin a welcome topic", "/pin-a-welcome-topic/"),
            (768, "Discourse Live", "Set up Discourse Live for meetings", "/set-up-discourse-live-for-meetings/"),
            (1440, "hosting", "Hosting and consultancy", "/discourse-hosting/"),
        ]:
            page.set_viewport_size({"width": width, "height": 844})
            page.locator('.md-header label[for="__search"]:visible, .md-search__button:visible').click()
            page.get_by_role("combobox", name="Search").fill(query)
            page.get_by_role("option", name=title, exact=True).click()
            expect(page).to_have_url(self.origin + path)

    def test_pilot_bookmark_and_guide_colour_preference(self):
        fragment = "#walkthroughs-to-try-on-a-test-forum"
        page = self.site_page("/" + fragment, color_scheme="light")
        expect(page).to_have_url(self.origin + "/practical-discourse/" + fragment)
        expect(page.locator(fragment)).to_be_in_viewport()
        for choice in ("__palette_1", "__palette_2"):
            page.locator(f'.md-header label[for="{choice}"]').click()
        expect(page.locator("body")).to_have_attribute("data-md-color-scheme", "slate")
        page.locator("footer").get_by_role("link", name="Managed hosting").click()
        expect(page.locator(".site-nav")).to_be_visible()
        page.locator(".site-nav").get_by_role("link", name="Practical Discourse").click()
        expect(page.locator("body")).to_have_attribute("data-md-color-scheme", "slate")
        expect(page.locator(".pd-footer__logo-dark")).to_be_visible()
