# ep001 QA report (DRAFT 540p, draft-540p.mp4)

Reviewer: QA agent. Method: ffprobe, ffmpeg ebur128/astats/blackdetect/freezedetect/silencedetect, timing JSON vs captions.ass vs build_draft.py, 17 extracted frames plus stills S04/S06/S10/S11/S13 vs the Khoa sheet. Frames in /tmp/claude-0/s/871315483201/scratchpad/qa/.
Time stamps are film time (voice time + 2.0 s lead).

## Overall verdict: PASS for draft (conditional), no FAIL in sections 1 to 4.
Four checks could not be done by ear (see "Not verified"). Two fixes (F1, F2) are needed before the final.

## Scores
| Area | Score |
|---|---|
| 1 Technical | 8 (draft limits known) |
| 2 Voice | 6 (not heard; only data checks) |
| 3 Sync | 6 (caption timing is estimated, not aligned) |
| 4 Content | 8 |
| 5 Visuals | 7 |
| 6 Story | 7 |

## 1 Technical: PASS
- Resolution 960x540, 25 fps, 310.0 s, H.264 + AAC. PASS for a draft (final must be 1920x1080). Note: audio is 96 kHz mono; convert to 48 kHz stereo for the final.
- Audio present. PASS.
- Loudness -14.7 LUFS (target -14, within 1 LU), LRA 3.1. PASS.
- True peak -1.3 dBTP (limit -1). PASS. Flat factor 0, no clipping. PASS.
- Black frames: only at 309.68 to 309.96 (the planned fade-out end). Frozen frames: none over 3 s (slow camera moves). PASS.
- Silence (-40 dB): none except the last 0.57 s. The pad keeps the track alive, so gaps in speech cannot be seen this way (see section 3).

## 2 Voice: PASS (data only) with open items
- Two voices are set per turn (Linh = Kiều Linh, Khoa = Ninh Đôn) and the timing JSON alternates them correctly in all 26 turns. Not heard: "clearly different", "no robot artefacts", pronunciation (numbers "sáu đến mười tám", "hơn một trăm sáu mươi", "rô-bốt", "chip"), cut words. NOT DONE BY EAR.
- Level evenness: LRA 3.1 LU, which is even. PASS.
- Same host voice as past episodes: no earlier episode exists (ep001 is the first). N/A.
- Turn timing is continuous (no gap or overlap between turns, ends at 300.0 s). Pauses between Linh's question and Khoa's answer are 0, so the dialogue may feel rushed. Listen for it.

## 3 Sync: PASS with a risk
- Mouth movement: none by design (stills). Known. Not scored as a defect, but see F4.
- Captions vs turns: all 26 turns have captions starting on the turn start, ending 0.05 s before the turn end. PASS at turn level.
- Inside a turn, the caption chunks are timed by character count (build_draft.py, `d=(end-st)*len(c)/tot`), not by real word timing. Drift of 0.5 to 1 s inside long Khoa turns is likely. NOT VERIFIABLE without listening. Risk, see F1.
- Fast captions (over 17 characters per second, very short): 2:xx "Là toán học." 47.6 s for 0.69 s; "Ba việc." at 246.4 s for 0.49 s (too short to read); also 74.9, 163.4, 185.9, 228.8, 287.4 s (1.0 to 1.2 s). Acceptable for 1 or 2, but "Ba việc." needs merging with the next chunk (F3).
- Cuts vs beats: every shot starts at a Linh question (cut at turn start, with a 0.5 s crossfade centred on it). PASS. Exception S01: Linh narration 2.0 to 16.5 s, shot S02 starts at 16.5 s while Linh's T1 question starts then. PASS.
- Long shots: S08 stays 160 to 179 s on Linh while Khoa speaks (known, 20 s). All other shots are 20 to 28 s with a single still and a slow zoom. Gap longer than 1 s without reason: the first 2.0 s (lead) and last 8 s (S15) have no voice by design. PASS.

## 4 Content: PASS
- Ideas: 1 maths (T2, T3) yes; 2 self-improving AI with 6 to 18 months and doubling (T1, T4) yes; 3 black box and cheating test (T5, T6) yes; 4 off switch (T7) yes; 5 robots/self-sufficiency and self-copying data centre (T8) yes. 5 of 5.
- Actions: 3 of 3 in T11 (do not accept "too late", tell leaders, join events/campaigns). Balance and arms-treaty idea in T9. Expert disagreement 10% to 90%+ in T1.
- Speaker-claim wording: present in T1, T2, T3, T6, T11, and the disclaimer in S14. Weaker spots where a claim reads as fact (see F5): T5 "chưa ai nhìn vào bên trong để hiểu nó muốn gì" (about 63 s... film 2:00); T7 "Một hệ thống đủ thông minh sẽ tránh làm điều đáng ngờ khi con người còn giữ công tắc" (film 2:43); T6 "May là người ta đã phát hiện ra" (film 2:20, new detail not in the brief); T9 "Chip tiên tiến rất ít... có thể được theo dõi" (film 3:30). None is shown as "verified", so no FAIL.
- Self-harm detail: none. Gore: none. T8 stays general ("Tôi không muốn mô tả chi tiết"). PASS.
- No long copy of the source: script is original wording. PASS. No sponsor read.

## 5 Visuals: PASS
- Variety: 15 stills; two-shots S02, S06, then S10 (over the shoulder). No run of more than 2. PASS.
- Characters vs sheets: Linh (S02, S06, S08, S10, S14) same face, hair, ao dai, hat, jade strap. Khoa (S02, S04, S06, S10 back view, S11, S13) same glasses, hair, cardigan and shirt as the sheet. PASS. Small points: Linh has no tulips in S02/S08/S10 (tulips on the table in S02, in her hands in S06/S14), acceptable. Khoa's face looks a little younger than "about 48" in S13; minor.
- Style: same soft 3D look. S03 library and S09 factory are a little more painterly/realistic than the others (known from pilot). Minor.
- Captions: DejaVu Sans Bold 28 px at 540p (5.2% of height), white for Linh and yellow for Khoa, black outline, bottom centre, max 85 characters in 2 lines. Vietnamese diacritics render correctly in all sampled frames (ắ, ữ, ệ, ỹ, ặ, ẫ). Readable at phone size. Captions sit over Linh's legs in S14 and over the bottom of S10 and S08 but cover no faces. The colour change white/yellow is the only speaker cue because there is no mouth animation.
- Nothing cut by the frame in stills; camera zooms stay at 1.08 to 1.10x. Grain is light.
- Story-visual mismatch: the "bridge" thread is broken. S14 shows a lit evening Hội An style covered bridge, while the brief says "the repaired stone bridge glowing behind her". S15 shows a different stone bridge (three round arches, no crack) from S01 (one wide arch with a crack). The viewer will not read S15 as "the same bridge, repaired" (F2).

## 6 Story: PASS (draft)
- Hook in first 5 s: weak. 0 to 2 s silent music and a fade-in on the bridge, first words at 2.0 s ("Có một cây cầu, và một bức tường đang nứt") as a calm metaphor. It is clear but not a strong hook. Consider starting voice at 0.5 s and cutting the fade-in to 0.6 s (F6).
- Order: intro, 12 turns, outro, clear. Ending: outro text, then 8 s silent bridge and fade-out. Clear ending, a little long because the final 8 s have only the placeholder pad.

## Not verified (could not hear)
Voice difference, naturalness, pronunciation, cut words, inside-turn caption sync, loudness feel versus the pad, whether the 0 s pause between question and answer feels natural, pad quality.

## Fixes with time stamps
| # | Time (film) | Fix | Priority |
|---|---|---|---|
| F1 | 18.9 to 44 s, 47.6 to 66.6 s, and all Khoa turns of 16 s or longer | Replace character-based caption splitting with word timings (forced alignment or TTS word marks) and listen once to check drift. | High |
| F2 | 302 to 310 s (S15) and 287 to 302 s (S14) | Regenerate S14 background and S15 so the bridge matches S01 (same stone wall, one wide arch), with the crack repaired. Then the "repaired bridge" ending works. | High |
| F3 | 246.4 s "Ba việc." (0.49 s) and 47.6 s "Là toán học." (0.69 s) | Merge with the next caption chunk, minimum 1.2 s per caption. | Medium |
| F4 | 160 to 179 s (S08 under T7 Khoa) | Cut to the switch/shadow still or add a second image mid-turn. Same for other 20 to 28 s static shots (S03, S05, S09, S12) if budget allows an extra still for each. | Medium |
| F5 | 2:00 (T5), 2:43 (T7), 2:20 (T6), 3:30 (T9) | Add "theo lời kể" or "có người cho rằng" to those lines (needs a script change and a new voice for the turn). Remove or hedge "May là người ta đã phát hiện ra". | Medium |
| F6 | 0 to 2 s | Shorten the silent lead to 0.5 to 1 s so the hook arrives in the first 5 s. | Low |
| F7 | final render | 1920x1080, 48 kHz stereo audio, re-measure loudness (aim -14 LUFS, true peak under -1), replace the pad with real music. | Final |
| F8 | pauses | Add 0.3 to 0.5 s between question and answer to ease the dialogue. | Low |

## Draft round 1 fixes (builder)
Done, no cost: first words start at 1.0 s (was 2.0 s); no caption shorter than 1.4 s; S08 gets a second picture (zoom on the wall switch) in the middle of T7; draft re-rendered as `film/draft-540p.mp4` (309 s).
Waiting for the user's yes (they cost credits): QA fix 2 (new S14 and S15 stills that match the S01 bridge, TopView about 0.4 credits) and QA fix 5 (add "theo lời kể" to T5, T6, T7, T9 and re-make those voice turns, vidIQ about 20 credits).
Not fixed: caption timing inside long turns uses character count, not word timing. Needs a listening check.

## Final files (no QA fixes 1 and 2 applied: the user said "don't fix")
- `film/ep001-wide-1080p.mp4`: 1920x1080, 309 s, -14.0 LUFS, true peak -1.4 dBFS, captions burned in.
- `film/ep001-tiktok-9x16.mp4`: 1080x1920, 309 s, same audio, blurred background, captions below the picture.
- Known problems left: S14 and S15 bridge does not match S01; claim wording in T5, T6, T7, T9 not extended; caption timing in long turns is by character count; no lip movement; placeholder music. The mp4 files are not in git (size). Rebuild: `python3 build_draft.py 1920 1080 base-1080p-nocap.mp4` with `NOCAP=1`, then `python3 finalize.py`.
