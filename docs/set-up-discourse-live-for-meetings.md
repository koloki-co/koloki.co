---
description: Keep quiet listeners in a Discourse Live meeting past 30 minutes, let more than eight people share video and check how many people can join.
---
# Set up Discourse Live for meetings

Half an hour into a presentation, several people who were listening on mute disappear from the call. Or the ninth person joins and can't turn on their camera. Both can happen with the default settings in [Discourse Live](https://meta.discourse.org/t/-/411337).

You'll need a forum administrator account and a working Live room. On a hosted or self-hosted forum, open **Admin → All site settings** at <code data-forum-path>/admin/site_settings</code>. If the settings below are missing, look for **Live enabled** under **Upcoming changes** at <code data-forum-path>/admin/config/upcoming-changes</code> or ask your host whether Live is available.

**Both site settings affect every Live room on the forum.** Note the current values and try the changes on a test forum first.

## Keep quiet listeners in the meeting

By default, Live disconnects people after 30 minutes of inactivity. Speaking, scrolling or moving the mouse over the forum can [reset the timer](https://github.com/discourse/discourse/blob/567de4f2dad888322bbbd45f4d4e98161e514a29/plugins/live/assets/javascripts/discourse/lib/live/idle-tracker.js). Someone watching a presentation on mute can be paying attention the whole time and still count as inactive.

1. In **All site settings**, search for `live_afk_disconnect_threshold_minutes`.
2. Set **Live afk disconnect threshold minutes** to `0` and select the tick to save.

![Live afk disconnect threshold minutes set to 0, with the tick to save the change.](assets/walkthroughs/live-afk-disconnect.png){ .pd-screenshot }

`0` switches off automatic disconnection for inactivity. Someone who walks away can now stay connected, so remind everyone to select **Leave room** when they finish. If you want to keep a cut-off, choose a time longer than the meeting, such as `90` for a one-hour meeting.

You can leave the other two timers alone. Live still marks someone idle after 5 minutes and mutes their microphone after 15 minutes by default. They can unmute when they want to speak.

## Let more than eight people share video

Live calls someone who shares their camera or screen a *publisher*. The default is eight publishers per room. Seven people on camera and one person sharing slides use all eight places. Other people can still join and listen if there's room.

1. Search for `live_video_max_publishers`.
2. Set **Live video max publishers** to the number of people who need to share at once. For example, use `12` for eleven people on camera and one sharing slides. Select the tick to save.

![Live video max publishers set to 12, with the tick to save the change.](assets/walkthroughs/live-video-max-publishers.png){ .pd-screenshot }

On a peer-to-peer call, more video puts extra strain on everyone's device and internet connection. If you expect two presenters and a dozen listeners, the default of eight is plenty.

If nobody can turn on a camera, check **Video** in the room editor and `live_video_allowed_groups` in the site settings. In a **Stage** room, listeners need to become speakers before they can share video.

## If someone can't join at all

A full room can leave someone looking at **Join live room** again, with no explanation. If this happens each time the meeting reaches the same number of people, check the attendance limit.

Open **Live rooms** at <code data-forum-path>/admin/plugins/live/live-rooms</code>, select the room name and look at **Max participants**.

![Max participants in the room editor, set here to admit 15 people.](assets/walkthroughs/live-room-capacity.png){ .pd-screenshot }

Then search the site settings for `live_max_room_participants` (default `50`). The [lower limit applies](https://github.com/discourse/discourse/blob/567de4f2dad888322bbbd45f4d4e98161e514a29/plugins/live/app/models/live/room.rb#L94-L97). For example, with the room set to `15` and the site set to `50`, fifteen people can attend. If you've allowed twelve to share video, the other three can still listen.

If the room limit is too low, increase **Max participants** for that room and select **Update**. Raising the site limit can affect other rooms too.

## Rehearse the meeting

Ask members to reload the forum and join a fresh call using ordinary accounts. If you've raised the video limit, ask a ninth person to turn on their camera while eight others are sharing. Check that another member can see them and that the sound is still clear.

Ask one person to mute their microphone and watch for more than 30 minutes without touching the forum. Check that they're still in the room, can hear the presenter and can unmute to reply.

To undo the changes, put back the values you noted, save each one and reopen the settings to check them.

## If video breaks up in larger meetings

If the picture freezes or the sound cuts out as more people switch on their cameras, try these two options:

1. **During the meeting**, ask some people to turn off their cameras while they listen. They can switch them back on when they speak or have something to show.
2. **For future meetings**, ask your Discourse administrator to [set up a LiveKit media server](https://github.com/discourse/discourse/blob/main/plugins/live/docs/livekit.md) for the room, or [contact Koloki for help](mailto:info@koloki.co). Each person sends their video to LiveKit once. The server forwards it to everyone watching, reducing the upload speed each person needs.

LiveKit takes effect when the next call starts. The limit on how many people can share video at once still applies.

**Targets Discourse:** `2026.12.0-latest`.
