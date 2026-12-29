---
description: Give members prompts when they start a topic in a Discourse category. This draft includes checks for the member composer.
---
# Add a category topic template

Give members a few prompts to answer when they start a topic. For example, a template in a **Repair help** category can ask what broke and what the member has already tried. The template fills in the composer; it doesn't make the prompts compulsory or rewrite existing topics.

Use a forum administrator and two categories on a disposable forum where an ordinary test member can start topics. Pick categories without existing templates so you can use one to check that the prompts don't appear elsewhere.

This walkthrough is a draft for reader testing. The path to the editor has been checked locally; saving the template and checking the member composer still need a full run.

## Set the template

1. Open the category from <code data-forum-path>/categories</code>. Use the wrench to edit the category, not the wrench in an individual topic.
2. If the editor only shows basic settings, turn on **Advanced settings**. Open **Template**.
3. If the editor toolbar offers **Switch to Markdown editor**, use it so you can paste the Markdown below. Paste it into the message editor, not the topic title placeholder, and save your changes:

    ```markdown
    **What are you trying to repair?**

    **What have you tried so far?**

    **Where are you stuck?**
    ```

## Check the composer

1. In a separate browser session, sign in as an ordinary member who can post in the category. Open the category and select **New Topic**. Use a fresh composer, not a saved draft.
2. Check that the three prompts are in the message body and that you can type below them. Close the composer and discard the draft without publishing it.
3. Open **New Topic** in the other category. The message body should be blank.

## Undo the exercise

Clear the template field and save. Start a fresh topic in that category as the test member and check that the message body is blank again.

[Using topic templates for categories on Discourse Meta](https://meta.discourse.org/t/using-topic-templates-for-categories/38295)

**Targets Discourse:** `2026.12.0-latest`.
