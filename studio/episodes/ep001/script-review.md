# ep001 script review (studio-script-checker rules)
Verdict: PASS after the fixes below. Waiting for the user to approve the new script before voice is made.

| Line | Problem | Old | New |
|---|---|---|---|
| T1 Khoa | "không may mắn" is vague | nếu chúng ta không may mắn | nếu mọi việc diễn ra theo hướng xấu |
| T3 Khoa | unclear whose work | công việc của nửa thế kỷ | công việc nghiên cứu của cả nửa thế kỷ |
| T4 Khoa | missing link from hammer to machine | (none) | + "Máy cũng có thể làm như thế với chính nó." |
| T5 Khoa | "đọc được nó muốn gì" sounds like a translation | đọc được | hiểu |
| T7 Khoa | answer starts with "Chỉ khi" and does not answer the question; "thoát ra" is unclear | Chỉ khi hệ thống chưa thoát ra | Không đơn giản vậy. Chỉ được khi hệ thống chưa thoát khỏi tầm kiểm soát |
| T8 Khoa | "tự vận hành được điện" is hard to follow | tự vận hành được điện, chip và nhà máy | tự lo được điện, chip và nhà máy cho mình |
| T9 Khoa | "không ai dẫn đầu" is vague | không ai thật sự dẫn đầu | chẳng ai thật sự an toàn |
| T10 Khoa | "giằng co" is a hard word | sự giằng co | mâu thuẫn |
| T11 Khoa | "người đại diện" can mean a manager | người đại diện | người đại diện dân cử |
| T12 Khoa | long, abstract ending | bảo vệ những điều chỉ con người mới mang đến cho thế giới | giữ gìn những giá trị chỉ con người mới có |

Lines S01, T2, T6 and S14 are clear and complete. No change.

## Risks (ask a native speaker if possible)
- "dân cử" is a formal word, but it is common in news. Alternative: "người đại diện của bạn trong chính quyền".
- Linh is from the south and Khoa from the north (voices). The words used are neutral. No dialect words.
- T4 and T8 are now a little longer. Check the timing in the draft.

## Round 2: more detail (user: "feels thin")
- Each Khoa turn now has 2 to 3 extra details from `brief.md`: expert disagreement (10% to 90%+), "open for 160+ years", doubling money, parent and child, black box, camera comparison, self-copying data centre idea, fast copying, car and plane safety laws, pressure on politicians.
- All new claims are still marked as opinions ("theo lời kể", "có người cho rằng"). No new facts outside the brief. Still no harmful detail in T8.
- Length: about 5,200 characters, about 5.2 minutes of voice (test rate: 261 characters = 15.6 s), plus music at the end. Fits the 6 minute plan. Old script was about 3,650 characters (3.6 min), too short for the shot table.
- Estimated voice cost: about 55 vidIQ credits (1 credit per 100 characters, per turn rounded up). Balance: 187.

## Full voice made (approved by user)
- `audio/voice-full.mp3`, 299.8 s (5:00), 5,196 characters, 52 vidIQ credits. Timing per turn: `audio/voice-full-timing.json`. Voices: Linh = Kiều Linh, Khoa = Ninh Đôn.
- The shot table in `scenes.md` was planned for 6:00. The film builder must retime the shots to this audio and add about 20 to 30 s of music, opening and ending around it.
