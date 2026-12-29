# Roadmap

[Practical Discourse](docs/practical-discourse.md) is Koloki's free guide to running a forum. It starts with the decisions a new administrator needs to make before inviting members. The long-term aim is a searchable reference for Discourse features, with written guides and task-based tutorials. Videos and courses are out of scope. The local preview also includes [Koloki's consultancy homepage](docs/index.md) and [hosting offer](docs/discourse-hosting.md).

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
- [~] **R3 - Prepare the public launch.** Koloki has chosen the combined site for `koloki.co`. Check the outgoing history, confirm the launch content and review branch protection. Set up page-level history links once the guide sources are public. Name a maintainer and backup. Run the manual Pages deployment only after approval.
- [x] **R12 - Bring Koloki's Discourse consultancy site and Practical Discourse together.** Both Git histories now meet in the combined local repository. Zensical serves Koloki at `/`, hosting at `/discourse-hosting/` and the guide at `/practical-discourse/`. The [migration checks](spec/koloki-migration.md) cover the handover to the existing Pages project and rollback. Publication is tracked in R3.
- [~] **R7 - Expand feature coverage.** Build a short onboarding path in the order a new forum admin needs it. Start with [Groups and categories](docs/groups-and-categories.md) before the private-category walkthrough; Koloki will choose the next topics and their order. Then use an inventory of documented and missing features to grow the searchable reference in batches that maintainers can review and keep current. First feature reference drafted on 6 December 2026: [How Discourse AI fits together](docs/how-discourse-ai-fits-together.md), from the Koloki Demo admin API and Discourse AI source (`2026.12.0-latest`, commit `567de4f`); member-facing checks and screenshots are still to do.
  - Reader testing is pending for [Pin a welcome topic](docs/pin-a-welcome-topic.md), [Add a category topic template](docs/add-a-category-topic-template.md), and [Move a topic to another category](docs/move-a-topic-to-another-category.md). The pin and move rehearsals passed on the disposable forum. The template rehearsal reached the editor but did not verify saving or the member composer.
- [x] **R41 - [Set up Discourse Live for meetings](docs/set-up-discourse-live-for-meetings.md).** Rehearsed on 29 December 2026 on disposable Discourse `2026.12.0-latest` (`567de4f2dad888322bbbd45f4d4e98161e514a29`). Restored the settings and discarded both labs.
  - With seven simulated cameras and one simulated screen share, a ninth ordinary member could join a 15-person room but couldn't share. After the admin raised the publisher limit from `8` to `12`, the ninth member could publish a test camera. Two browser sessions separately confirmed video delivery. Network capacity for twelve streams remains untested.
  - Advancing a muted member's browser clock by 31 minutes triggered disconnection at `30` and left the member connected at `0` with auto-mute still active.
  - Lowering the room limit to `8` prevented the ninth person joining. The server reported a full room but the member saw the join button again. Restoring the room limit to `15` let the same member in.
- [ ] **R8 - Keep the docs current.** Review Discourse release notes for changes that affect published pages. Prioritise rechecking instructions where stale guidance could cause harm, and flag affected pages that cannot be checked promptly. Consider inviting community reports and pull requests that name the affected page and Discourse version, with Koloki reviewing changes before publication.
- [ ] **R9 - Revisit versioned publishing if needed.** If Git history proves too hard for `stable` readers to use, evaluate [Zensical's versioning support with mike](https://zensical.org/docs/compatibility/mkdocs/mike/) for a limited set of snapshots rather than one site per release.

## Guide backlog

Check the current Discourse documentation and rehearse each task with fictional data before writing a walkthrough.

- [ ] **R13 - Run a membership organisation on Discourse.**
- [ ] **R14 - Back up a self-hosted Discourse to Amazon S3 and test a restore.**
- [ ] **R15 - Expand the written guides for new forum administrators.**

### Getting ready to invite members

- [ ] **R16 - Plan the first day of a new forum.**
- [ ] **R17 - Give members a clear way to report a problem.**
- [ ] **R18 - Replace the default branding and welcome text.**
- [ ] **R19 - Invite one member and follow their first visit.**
- [ ] **R20 - Give the first members something to reply to.**
- [ ] **R21 - Schedule an announcement.**

### Helping members use the forum

- [ ] **R22 - Follow a category without getting every reply.**
- [ ] **R23 - Reduce email without missing direct replies.**
- [ ] **R24 - Put a forum on a phone's home screen.**
- [ ] **R25 - Find a previous answer and return to it later.**
- [ ] **R26 - Reply with a quotation and a useful link preview.**
- [ ] **R27 - Reply by email without publishing a signature.**
- [ ] **R28 - Add a link to message the right team.**
- [ ] **R29 - Choose a meeting time across time zones.**

### Managing discussions

- [ ] **R30 - Tidy up duplicate tags.**
- [ ] **R31 - Reorganise several topics together.**
- [ ] **R32 - Slow down a heated discussion.**
- [ ] **R33 - Check how a flagged post reaches moderators.**
- [ ] **R34 - Track work on a category board.**

### Running the service

- [ ] **R35 - Decide whether a feature needs a plugin.**
- [ ] **R36 - Diagnose an upload size error.**
- [ ] **R37 - Investigate a sudden rise in bounced email.**
- [ ] **R38 - Preserve old topic links when changing domain.**
- [ ] **R39 - Count active group members without exporting addresses.**
- [ ] **R40 - Hand over a newly installed forum.**
