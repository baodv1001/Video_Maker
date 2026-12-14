# Video studio pipeline
Input: a source video (two people talking). Output: a new episode with our own content.

| Step | Agent | Output | Gate |
|---|---|---|---|
| 1 | `studio-summarizer` | `episodes/<ep>/brief.md` | User reads brief |
| 2 | `studio-cast-designer` | model sheet in `review/`, `guest.md` | **User approves cast** |
| 3 | `studio-scene-designer` | `scenes.md` | User reads scene list |
| 3b | `studio-still-maker` | TopView stills in `stills/` | **User approves price, then the stills** |
| 3c | `studio-script-checker` | fixed script in `scenes.md`, `script-review.md` | **User approves script before voice is paid** |
| 4 | `studio-video-builder` | draft, then final MP4 (uses `cinecode`: stills + camera moves + voice) | |
| 5 | `studio-qa` | `qa-report.md` | Fix loop, max 2 rounds |

Look: soft 3D animated stills (TopView). Fixed host: Linh (`cast/host.md`). One new guest for each episode.
Start an episode: send a video link and an episode id (example: ep001).
