# Koloki migration checks

Koloki approved the combined site for `koloki.co` on 29 December 2026. The GitHub repository is `koloki-co/koloki.co`, previously `koloki-co/koloki.co-website`. The Pages workflow checks the owner, repository ID `1303800653` and `main` branch so the rename keeps the same deployment environment. Keep the custom domain and DNS in place.

## Repository handover

The local merge joins the Practical Discourse history to all 14 commits of the original website through `cf800b39e028bc043594f8eac617d5eaaa926386`. The commercial pages were already in the Zensical preview. The merge keeps that layout, carries the domain file into `docs/CNAME` and replaces the old workflow that uploaded the whole checkout. Use `s/docs` in place of the old `s/up` preview script. There is no second copy of the static pages to maintain.

The website's `main` and the last successful Pages run both pointed to `cf800b3` on 29 December. Pages used GitHub Actions with HTTPS enforced for `koloki.co` and the `github-pages` environment restricted to `main`. Check these again before handover. Keep the old checkout and any untracked planning notes intact.

The first PR uses `handover/koloki-site`. It retains the guide backlog titles and original website commits and omits private sources from the roadmap and commit messages. Keep the original Practical Discourse history in a local archive. Start future changes from the public `main`. Never merge the private history back in or push a mirror of the local repository.

Before pushing, check **every outgoing commit**, including commit messages, for restricted sources and local notes. If the upstream site has changed, reconcile its changes before proceeding. Never force-push the merged history.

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

1. Test both [preview routes](../README.md#quick-start) on phones and desktop. Ask a first-time administrator to plan access and check a private category without coaching. Koloki chose to proceed before the earlier estimate of 15-25 verified guides. Review the pages marked as drafts before release. The workflow builds every page in `docs/`, including its search and sitemap entries.
2. Compare any later commercial changes with the imported version. Confirm the £5,000 plus VAT annual price, capacity limits, hosting location, single sign-on, backup retention, exclusions and response times against the service agreement. Confirm permission for the copy, styling, fonts, quotes, portraits and logos before any repository or site publication.
3. Run the [local checks](../agent-instructions.md) on the public candidate. Confirm both public paths, links, canonical URLs and sitemap. Check for old asset links requiring redirects. Review production branch protection with Koloki: `main` was unprotected at inspection. After approval, open a PR against `main` and wait for CI before merging. Use a merge commit for the handover to preserve both histories.
4. Record the last working revision and Pages settings. Keep a copy of its public files. Once CI passes and publication is approved, run **Publish Koloki** on `main`. The workflow tests the generated pages and uploads only `site/`. Leave the custom domain and DNS in place.
5. Check HTTPS, both commercial pages and anchors, the enquiry links, guide search and a walkthrough from outside the deployment. Retain the old site until Koloki accepts the result.

## Rollback

If the build fails before deployment, leave the running site in place. For a failure after deployment, revert the affected changes in a recovery PR, run CI and publish from `main` after approval.

For a return to the original static website at `cf800b3`, keep the manual workflow and replace its build and test steps in the recovery PR with a clean staging step that copies just `index.html`, `discourse-hosting/index.html`, `styles.css`, `assets/` and `CNAME` from that revision into `site/`, preserving the paths. Check the staged pages and their assets, then deploy that artefact from `main` and verify both live URLs. Do not rerun the original workflow that published the repository root.
