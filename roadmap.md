# Roadmap

Practical Discourse starts with a written onboarding path for people whose Discourse forum is up and running. It will cover the decisions that need attention early and explain what can wait. The long-term aim is a searchable reference for all Discourse features, with written feature references and task-based tutorials. Videos and courses are out of scope. [Koloki Ltd](https://koloki.co/) owns and maintains the site as a free service to the Discourse community. The site links to Koloki so readers who want paid Discourse help can find it.

## Version policy

- Maintain one set of docs targeting Discourse's `latest` release channel. Show the specific Discourse version each feature page and tutorial targets. Record the exact build and verification date when tested; mark untested pages as drafts and outdated checks as **Needs recheck**. A documentation edit is not a verification.
- For readers on `stable`, link to each page's Git history so they can find earlier instructions when a feature changes. Git history is a fallback, not a promise that every release has a matching guide.
- Don't maintain a separate copy for every Discourse release. Revisit versioned publishing only if readers regularly need older instructions and maintainers can support a small number of snapshots.

## Milestones

Legend: [x] done, [~] in progress, [ ] not started.

- [x] **R1 - Build the local Zensical pilot.** Start here and one draft recipe for private categories.
- [x] **R6 - Add version and edit metadata.** Zensical's native [`git-revision-date-localized`](https://zensical.org/docs/compatibility/mkdocs/plugins/#git-revision-date-localized) integration shows **Page last edited** on each page and **Site last edited** in the shared footer. CI checks out full Git history. The pilot tutorial shows **Targets Discourse** separately from its verification status.
- [~] **R2 - Verify the private-category recipe.** The simplified editor was replayed on a disposable forum. Member, non-member and signed-out checks passed, the test fixtures were removed, and the guide now shows the permissions screen. A first-time admin still needs to follow the guide without coaching.
- [~] **R10 - Build agent-led walkthrough authoring.** Anonymous inspection and version-stamped screenshots work on Koloki Demo. The private-category rehearsal now runs end to end locally with dedicated sessions, screenshots and cleanup. Provision dedicated sessions and automate credential refresh for authenticated runs on Koloki Demo. See the [Demo authoring workflow](spec/demo-authoring.md).
- [~] **R11 - Add a resettable local Discourse Docker instance.** The private-category rehearsal starts and discards a fresh local forum from a pinned image. Document how to build the lab from scratch on another machine and allow the general screenshot tools to target it explicitly without changing their Demo default.
- [ ] **R3 - Prepare the public launch.** Review the branded pilot and confirm the destination. Set up page-level Git history links once the repository has an approved public URL. Name a maintainer and backup before expanding. Configure GitHub Pages and publish only with approval.
- [ ] **R12 - Bring Koloki's Discourse consultancy site and Practical Discourse together.** Plan a consultancy landing page that links clearly to the free manuals and walkthroughs. Inventory the existing static site's pages and URLs, plan redirects, and review the combined site's navigation before any approved migration or cutover.
- [~] **R7 - Expand feature coverage.** Build a short onboarding path in the order a new forum admin needs it. Start with [Groups and categories](docs/groups-and-categories.md) before the private-category walkthrough; Koloki will choose the next topics and their order. Then use an inventory of documented and missing features to grow the searchable reference in batches that maintainers can review and keep current. First feature reference drafted on 6 December 2026: [How Discourse AI fits together](docs/how-discourse-ai-fits-together.md), from admin API observations on Koloki Demo; member-facing checks and screenshots are still to do.
  - Reader testing is pending for [Pin a welcome topic](docs/pin-a-welcome-topic.md), [Add a category topic template](docs/add-a-category-topic-template.md), and [Move a topic to another category](docs/move-a-topic-to-another-category.md). The pin and move rehearsals passed on the disposable forum. The template rehearsal reached the editor but did not verify saving or the member composer.
- [ ] **R8 - Keep the docs current.** Review Discourse release notes for changes that affect published pages. Prioritise rechecking instructions where stale guidance could cause harm, and flag affected pages that cannot be checked promptly. Consider inviting community reports and pull requests that name the affected page and Discourse version, with Koloki reviewing changes before publication.
- [ ] **R9 - Revisit versioned publishing if needed.** If Git history proves too hard for `stable` readers to use, evaluate [Zensical's versioning support with mike](https://zensical.org/docs/compatibility/mkdocs/mike/) for a limited set of snapshots rather than one site per release.

## Guide backlog

Check the current Discourse documentation and rehearse each task with fictional data before writing a walkthrough.

- [ ] **R13 - Run a membership organisation on Discourse.**
- [ ] **R14 - Back up a self-hosted Discourse to Amazon S3 and test a restore.**
- [ ] **R15 - Expand the written guides for new forum administrators.**
