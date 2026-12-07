# Make a category private to a group

Create a category where members of a named group can read, reply and start topics. Other ordinary users should be unable to open the category or its topics, even if someone sends them a direct link.

**Status:** Draft. Source-checked on 6 December 2026; the procedure has not yet been replayed on a recorded Discourse build. Try it on a disposable forum, not with real private content.

**Targets Discourse:** `2026.12.0-latest`. This is the intended version, not a verification result.

**Who can do this:** A forum administrator. This guide covers a new top-level category on an already-running forum. It does not cover making previously public material confidential or changing permissions on subcategories.

The navigation screenshots are from Koloki Demo, running `2026.12.0-latest` (commit `567de4f2`). They show where to start; they don't show the admin forms or verify the permissions.

## Prepare the group

Open **Groups** (look under **More** in the sidebar, or visit <code data-forum-path>/g</code> on your forum).

![The Groups link in the sidebar’s More menu.](assets/private-category/groups-menu.png)

Create a group such as `event-organisers`, or use an existing group whose membership you control. Check that users cannot join it without approval. Add an ordinary test member to the group and keep a second ordinary test account outside it. Neither account should have staff privileges.

## Create the category

1. Open **Categories** (<code data-forum-path>/categories</code>) and choose **New Category**. Give it a test name such as **Organiser test area**. Leave its parent blank.

    ![The Categories tab is selected, next to Latest and Hot.](assets/private-category/categories-tab.png)

2. If the form shows **Public** and **Private**, select **Private** and choose `event-organisers`. If your form instead has a **Security** tab, add `event-organisers` with **See**, **Reply** and **Create**, then remove `everyone`. If you do not see those controls, look under **Advanced settings**. Do not add another broad group such as a trust-level group to make the category show up.
3. Save. Reopen the category editor and confirm the permission list contains only the intended group and any explicitly authorised exceptions. Administrators retain access separately. If the list does not match what you intended, stop before posting any real content.

## Prove who can get in

1. In a separate browser profile, sign in as the test group member. Find the category, create a harmless test topic and post a reply. Copy the category and topic URLs.
2. In another session, sign in as the non-member. Check that the category is absent from the category list. Open **both URLs directly** and confirm neither exposes the content. A missing category in the list alone doesn't prove that its topics are private.
3. On a public forum, open both URLs in a signed-out window as well. On a login-required forum, confirm the visitor is sent to sign-in, then rely on the signed-in non-member check for the category restriction.

If the non-member can open either URL, check their group memberships and the category's security list. Test again in a fresh session. Do not use your admin account as a substitute for the non-member.

## Undo the exercise

Remove the test topic and the empty test category once you've finished. Remove the test group only if it was created for this exercise and is not used elsewhere. If you applied the change to an existing category instead, use a recorded permissions baseline and review any content added while it was private **before restoring broader access**. Changing permissions does not recall material previously seen or emailed.

## Official references

- [Create a group](https://meta.discourse.org/t/creating-groups-in-discourse/197220)
- [Understand group and category permissions](https://meta.discourse.org/t/understanding-groups-and-category-permissions/87678)
- [Simplified category setup](https://meta.discourse.org/t/simplified-category-setup/394971)
