# Koloki migration checks

The combined site is for local review. The live Koloki site remains the source of commercial changes until Koloki agrees a handover. Keep the current deployment, domain settings and DNS in place.

## Source and URLs

The homepage, hosting page and stylesheet matched the live files when compared on 28 December 2026. The source was `koloki.co-website` at `cf800b3`. This project imports those pages, their styling, the linked portraits, project artwork and client logos. It uses the existing Koloki SVG and the three font files loaded by the original pages in Chromium: `calistoga-heading.woff`, `futura-mono.woff` and `futura-label-bold.woff`. Each face now has one declaration. See the [rights notice](../LICENSES/LicenseRef-Koloki-Website.txt).

| Destination | Behaviour in the preview |
| --- | --- |
| `/` | Koloki homepage. Keep `#top`, `#consultancy`, `#opensource`, `#about`, `#testimonials`, `#trusted` and `#contact`. |
| `/discourse-hosting/` | Managed hosting offer. Keep `#enquire` and the email subject `Hosted Discourse enquiry`. |
| `/practical-discourse/` | Free guide introduction. Old local bookmarks to the introduction's headings at `/` forward here with JavaScript enabled. The homepage also links to the guide without JavaScript. |
| Existing guide pages | Keep each top-level path, including `/make-a-category-private-to-a-group/`. The navigation groups do not change the paths. |
| `dsc.koloki.co`, `clip.koloki.co` and `demo.koloki.co` | Separate services. Leave their deployments and DNS alone. |

The commercial pages share a template without the documentation sidebar. A phone shows Home and Practical Discourse beside a menu. The guide keeps Zensical search, colour preferences and **Your forum**. Search indexes both commercial pages as well as the guides. Both layouts link to `info@koloki.co` in the footer.

## Before publication

1. Test both [preview routes](../README.md#quick-start) on phones and desktop. Ask a first-time administrator to plan access and check a private category without coaching. Review readiness at about 15-25 verified guides. Keep drafts out of the public build, sitemap and search until reviewed. The local preview includes them for testing.
2. Compare any later commercial changes with the imported version. Confirm the £5,000 plus VAT annual price, capacity limits, hosting location, single sign-on, backup retention, exclusions and response times against the service agreement. Confirm permission for the copy, styling, fonts, quotes, portraits and logos before any repository or site publication.
3. Agree the owning repository and deployment with Koloki. Check for other published links, including old asset URLs, and test any necessary redirects. The two live page paths above need no redirect. Build at the origin root, check canonical URLs and the sitemap against the intended public pages and run the [local checks](../agent-instructions.md). Publish only the reviewed contents of `site/`. Exclude authoring files, private notes, the roadmap and forum sources.
4. Before an approved switch, record the current deployment revision, Pages custom-domain settings and DNS values. Keep a copy of the last working public files. Check whether the existing host can serve the new build without DNS changes. Get explicit approval for deployment and any domain changes.
5. After switching, check HTTPS, both commercial pages and anchors, the enquiry links, guide search and an existing walkthrough from outside the deployment. If a check fails, restore the saved deployment and any changed domain settings or DNS records, then check both original pages again. Retain the old deployment until Koloki accepts the result.
