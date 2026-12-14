# Video studio pipeline
Input: a source video (two people talking). Output: a new episode with our own content.

| Step | Agent | Output | Gate |
|---|---|---|---|
| 1 | `studio-summarizer` | `episodes/<ep>/brief.md` | User reads brief |
| 2 | `studio-cast-designer` | model sheet in `review/`, `guest.md` | **User approves cast** |
| 3 | `studio-scene-designer` | `scenes.md` | User reads scene list |
| 4 | `studio-video-builder` | draft, then final MP4 (uses `cinecode`) | |
| 5 | `studio-qa` | `qa-report.md` | Fix loop, max 2 rounds |

Fixed host: Linh (`cast/host.md`). One new guest for each episode.
Start an episode: send a video link and an episode id (example: ep001).
