---
description: Pin a welcome topic in one Discourse category, check where it appears for a new member and remove the pin.
---
# Pin a welcome topic

Give new members a place to start. A category pin puts your welcome topic at the top of that category without pinning it across the whole forum.

Use a forum administrator and a category that ordinary test members can read. Use a disposable forum for this exercise. If the category already has a welcome topic, check it first rather than creating a duplicate.

## Write and pin the topic

1. Open the category from <code data-forum-path>/categories</code> and select **New Topic**. Check that the composer shows the category you meant to use.
2. Give the topic a clear title, such as **Welcome to the repair café**. Say who the forum is for and give readers one thing to do. For example: “We share tips on repairing everyday things. Say hello and tell us one thing you'd like to learn to fix.” Select **Create Topic**.
3. Open the wrench in the topic's action bar below the discussion and choose **Pin Topic…**. This opens **Feature this topic**.
4. In the section for the current category, open **Select a timeframe** and choose a future end date, such as **Tomorrow** if you're checking the pin today. Select **Pin Topic**, not **Pin Topic Globally**.

    ![The General category pin section, with Tomorrow selected above the Pin Topic button.](assets/walkthroughs/pin-welcome-topic.png){ .pd-screenshot }

## Check what a new member sees

Sign in as an ordinary test member who hasn't read the welcome topic. Open the category's topic list and look for the pin icon next to the welcome topic among any other pinned topics. Open it and check that the next action is clear. If the test member has already read or dismissed the pin, use a fresh test account: members can clear pins for themselves without unpinning the topic for everyone.

## Undo the exercise

Open the same wrench menu and use **Un-Pin Topic** in the **Feature this topic** dialog. Refresh the category as an ordinary member who hasn't opened the topic, and check that the topic is still listed without a pin. Delete the topic only if you created it for the exercise and nobody needs its replies.

[More on pinning topics on Discourse Meta](https://meta.discourse.org/t/how-can-i-manually-pin-a-topic-to-the-top/95405)

**Targets Discourse:** `2026.12.0-latest`.
