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
- [ ] **R2 - Verify the private-category recipe.** Replay on a disposable forum, record the exact Discourse build, test member and non-member sessions, and check rollback. Ask a first-time admin to follow the guide without coaching.
- [~] **R10 - Build agent-led walkthrough authoring.** Scope `dsc` and Playwright to Koloki Demo. Anonymous inspection and version-stamped screenshots work. Provision dedicated role sessions and automate credential refresh, run-owned fixtures, verification and cleanup. Prove the complete workflow on the first tutorial Koloki selects. See the [Demo authoring workflow](spec/demo-authoring.md).
- [ ] **R11 - Add a resettable local Discourse Docker instance.** Keep Koloki Demo for the first walkthroughs. Use a standard Discourse Docker install rather than development mode for walkthroughs that need a fresh site or change site-wide settings. Pin the Discourse build, use only fictional fixtures, and automate resetting the site between runs. Allow the screenshot tools to target this instance explicitly without changing their Demo default.
- [ ] **R3 - Prepare the public launch.** Review the branded pilot and confirm the destination. Set up page-level Git history links once the repository has an approved public URL. Name a maintainer and backup before expanding. Configure GitHub Pages and publish only with approval.
- [~] **R7 - Expand feature coverage.** Build a short onboarding path in the order a new forum admin needs it. Start with [Groups and categories](docs/groups-and-categories.md) before the private-category walkthrough; Koloki will choose the next topics and their order. Then use an inventory of documented and missing features to grow the searchable reference in batches that maintainers can review and keep current. First feature reference drafted on 6 December 2026: [How Discourse AI fits together](docs/how-discourse-ai-fits-together.md), from admin API observations on Koloki Demo; member-facing checks and screenshots are still to do.
- [ ] **R8 - Keep the docs current.** Review Discourse release notes for changes that affect published pages. Prioritise rechecking instructions where stale guidance could cause harm, and flag affected pages that cannot be checked promptly. Consider inviting community reports and pull requests that name the affected page and Discourse version, with Koloki reviewing changes before publication.
- [ ] **R9 - Revisit versioned publishing if needed.** If Git history proves too hard for `stable` readers to use, evaluate [Zensical's versioning support with mike](https://zensical.org/docs/compatibility/mkdocs/mike/) for a limited set of snapshots rather than one site per release.
