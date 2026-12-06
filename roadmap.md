# Roadmap

Practical Discourse will document as many Discourse features as we can maintain, with written feature references and task-based tutorials. Videos and courses are out of scope. [Koloki Ltd](https://koloki.co/) owns and maintains the site as a free service to the Discourse community. The site will link to Koloki so readers who want paid Discourse help can find it.

## Version policy

- Maintain one set of docs targeting Discourse's `latest` release channel. Show the specific Discourse version each feature page and tutorial targets. Record the exact build and verification date when tested; mark untested pages as drafts and outdated checks as **Needs recheck**. A documentation edit is not a verification.
- For readers on `stable`, link to each page's Git history so they can find earlier instructions when a feature changes. Git history is a fallback, not a promise that every release has a matching guide.
- Don't maintain a separate copy for every Discourse release. Revisit versioned publishing only if readers regularly need older instructions and maintainers can support a small number of snapshots.

## Milestones

Legend: [x] done, [~] in progress, [ ] not started.

- [x] **R1 - Build the local Zensical pilot.** Start here and one draft recipe for private categories.
- [ ] **R6 - Add version and edit metadata.** Use Zensical's native [`git-revision-date-localized`](https://zensical.org/docs/compatibility/mkdocs/plugins/#git-revision-date-localized) integration to show **Page last edited** on every feature page and tutorial and **Site last edited** in the shared footer. Keep full Git history in CI and check that both dates render in the built site. Add a visible **Targets Discourse** field and keep verification status separate from edit dates.
- [ ] **R2 - Verify the private-category recipe.** Replay on a disposable forum, record the exact Discourse build, test member and non-member sessions, and check rollback. Ask a first-time admin to follow the guide without coaching.
- [ ] **R3 - Prepare the public launch.** Review the pilot, add Koloki attribution and a link to its site, and confirm the destination. Name a maintainer and backup before expanding. Configure GitHub Pages and publish only with approval.
- [ ] **R7 - Expand feature coverage.** Keep an inventory of documented and missing features. Start with common tasks such as categories, groups, moderation and notifications. Add feature references and tutorials in batches that the maintainers can review and keep current.
- [ ] **R8 - Keep the docs current.** Review Discourse release notes for changes that affect published pages. Prioritise rechecking instructions where stale guidance could cause harm, and flag affected pages that cannot be checked promptly. Consider inviting community reports and pull requests that name the affected page and Discourse version, with Koloki reviewing changes before publication.
- [ ] **R9 - Revisit versioned publishing if needed.** If Git history proves too hard for `stable` readers to use, evaluate [Zensical's versioning support with mike](https://zensical.org/docs/compatibility/mkdocs/mike/) for a limited set of snapshots rather than one site per release.
