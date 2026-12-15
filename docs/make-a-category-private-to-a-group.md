# Make a category private to a group

Create a category where members of a named group can read, reply and start topics. Other ordinary users should be unable to open the category or its topics, even if someone sends them a direct link.

**Status:** Verified on 15 December 2026 on a disposable forum using the simplified category editor. A group member could start a topic and reply; a non-member and a signed-out visitor could not open the category or topic directly. The older **Security** tab instructions were checked against the official documentation, not replayed.

**Targets Discourse:** `2026.12.0-latest` (tested on commit `567de4f2dad888322bbbd45f4d4e98161e514a29`).

**Who can do this:** A forum administrator. This guide covers a new top-level category on an already-running forum. It does not cover making previously public material confidential or changing permissions on subcategories.

New to Discourse? Start with [Groups and categories](groups-and-categories.md) to see how group membership and category permissions work together.

## Prepare the group

Open **Groups** (look under **More** in the sidebar, or visit <code data-forum-path>/g</code> on your forum).

![The Groups link in the sidebar’s More menu.](assets/private-category/groups-menu.png)

Create a group such as `event-organisers`, or use an existing group whose membership you control. Check that users cannot join it without approval. Add an ordinary test member to the group and keep a second ordinary test account outside it. Neither account should have staff privileges.

## Create the category

1. Open **Categories** (<code data-forum-path>/categories</code>) and choose **New category**. If Discourse asks for a category type, choose **Discussion**. Give it a test name such as **Organiser test area**. Leave **Subcategory of** set to **None**.

    ![The Categories tab is selected, next to Latest and Hot.](assets/private-category/categories-tab.png)

2. Under **Visibility**, select **Private** and choose `event-organisers` under **Which groups can see and post in this category**. If your form only offers a **Security** tab, add `event-organisers` with **See**, **Reply** and **Create**, then remove `everyone`. Do not add another broad group such as a trust-level group to make the category show up.

    ![The new category has Private selected and event-organisers as the group that can see and post.](assets/private-category/select-private-group.png)

3. Choose **Create category**, then reopen the category editor. Confirm the category is still **Private** and lists only the intended group and any explicitly authorised exceptions. Administrators retain access separately. If the access list does not match what you intended, stop before posting any real content.

## Prove who can get in

1. In a separate browser profile, sign in as the test group member. Find the category, create a harmless test topic and post a reply. If Discourse asks you to wait before replying, wait for the displayed time. Copy the category and topic URLs.
2. In another session, sign in as the non-member. Check that the category is absent from the category list. Open **both URLs directly** and confirm neither exposes the content. A missing category in the list alone doesn't prove that its topics are private.
3. On a public forum, open both URLs in a signed-out window as well. On a login-required forum, confirm the visitor is sent to sign-in, then rely on the signed-in non-member check for the category restriction.

If the non-member can open either URL, check their group memberships and the category's security list. Test again in a fresh session. Do not use your admin account as a substitute for the non-member.

## Undo the exercise

Remove the test topic and the empty test category once you've finished. Remove the test group only if it was created for this exercise and is not used elsewhere. If you applied the change to an existing category instead, use a recorded permissions baseline and review any content added while it was private **before restoring broader access**. Changing permissions does not recall material previously seen or emailed.

## Official references

- [Create a group](https://meta.discourse.org/t/creating-groups-in-discourse/197220)
- [Understand group and category permissions](https://meta.discourse.org/t/understanding-groups-and-category-permissions/87678)
- [Simplified category setup](https://meta.discourse.org/t/simplified-category-setup/394971)
