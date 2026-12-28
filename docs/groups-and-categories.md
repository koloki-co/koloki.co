---
description: Plan which Discourse groups can read, reply and start topics in each category before inviting members.
---
# Groups and categories

**A group is a set of people. A category is a place for topics.** A category's permissions connect the two: they say what members of each group can do there.

This draft explains how to plan access before you open the admin screens.

## A Discourse group isn't a WhatsApp group

In WhatsApp, a group is both a list of members and the chat those members share. In Discourse, those are separate decisions. Put the people in a **group** and the discussions in a **category**. Creating a group doesn't create a category for it, and creating a category doesn't create a matching group.

![In Discourse, the Organisers group contains people. Category permissions let them see, reply to and create topics in Event planning, a separate category.](assets/groups-and-categories.svg){ .pd-concept-diagram }

That separation means the same group can have access to several categories. A category can also give different groups different access. You don't need to copy a membership list each time you create a place to talk.

Use those words in your welcome topic and when helping members: “Post in the **Event planning category**” and “Ask to join the **Organisers group**.” One tells people where to go; the other tells them how to get access.

## How category permissions work

Imagine you're setting up a category called **Event planning**. The organisers should be able to start discussions, and volunteers should be able to read those discussions and reply.

| Group | Permissions in Event planning | What members can do |
| --- | --- | --- |
| Organisers | See, Reply, Create | Read topics, reply, and start new topics. |
| Volunteers | See, Reply | Read topics and reply, but not start new ones through this group. |

Permissions add up across groups. If Sam is in both groups, Sam can start a topic because **Organisers** grants **Create**. If you leave **See** enabled for `everyone`, adding the two groups does not make the category private.

## Which thing should you change?

- **Someone new should have organiser access:** add them to **Organisers**. Check what else that group can access first, because membership applies wherever the group has permissions.
- **Volunteers should be able to start topics in Event planning:** give **Volunteers** the **Create** permission in that category. You don't need to change who's in the group.

When you're ready to try this, follow [Make a category private to a group](make-a-category-private-to-a-group.md). Check access as an ordinary member and non-member. Administrators can see private categories, so an admin account can't tell you whether other people are kept out.

## Official reference

- [Understanding groups and category permissions](https://meta.discourse.org/t/understanding-groups-and-category-permissions/87678)

**Targets Discourse:** `2026.12.0-latest`.
