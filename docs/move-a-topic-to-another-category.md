---
description: Move an entire Discourse discussion to another category and check that its replies, links and audience are intact.
---
# Move a topic to another category

Move a discussion that started in the wrong place without splitting its replies into a second topic. This exercise moves a fictional topic between two categories with the same access rules.

Use a forum administrator and two categories with the same permissions on a disposable forum. If you plan to move a real topic, stop if the destination has different access rules: moving the topic can change who can read the entire discussion.

For example, start **Welcome to the repair café** in **General** and use **Site Feedback** as the destination, if both categories have the same permissions. Sign in as an ordinary test member and reply, “I would like to learn how to repair a bicycle puncture.” Note the original category and copy the topic URL before you move it.

## Change the topic's category

1. As the administrator, open the topic and select the pencil beside its title. The pencil on the first post edits the post body instead.
2. Use the category picker in the title editor to select the destination. Leave the title unchanged and select the tick to save.

    ![Site Feedback selected beneath the unchanged title, with the tick to save below the category picker.](assets/walkthroughs/move-topic-category-picker.png){ .pd-screenshot }

## Check that the whole topic moved

As the ordinary test member, open the original topic URL. Check that the destination category appears beneath the title and that both the original post and the reply are still there. Seeing the destination as an administrator doesn't tell you whether members can still get in.

## Undo the exercise

Use the title editor to move the topic back to the original category. Open the original topic URL again as your test member and check that the original category is shown. Moving a topic back from a wider audience doesn't undo anything people may already have read.

[Moving a topic to another category on Discourse Meta](https://meta.discourse.org/t/move-topic-to-other-category/160090)

**Targets Discourse:** `2026.12.0-latest`.
