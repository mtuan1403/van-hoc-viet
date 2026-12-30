# van-hoc-viet

[Tiếng Việt](README.md) · **English**

**Seven agent skills that help AI write Vietnamese in the right style for each genre**: fiction, poetry, essays and memoir, stage, folk and classical prose, translation, and criticism. They work in Claude Code, Codex, Cursor and other agents that support Agent Skills.

[![MIT license](https://img.shields.io/badge/license-MIT-2c2f7c)](LICENSE)

```bash
npx skills add mtuan1403/van-hoc-viet --skill '*' -g -a claude-code
```

[What it is based on](#what-it-is-based-on) · [Seven skills](#seven-skills) · [Examples](#examples) · [Try it](#try-it) · [Install](#install) · [How it works](#how-it-works) · [Sources and limits](#sources-and-limits) · [Contributing](#contributing)

## What it does

AI-written Vietnamese tends to go wrong in three ways: sentences read like translated English, characters address each other in ways that don't fit their relationship, and every genre comes out in the same voice. Vietnamese has no neutral "I" and "you", so the second problem shows in almost every line of dialogue.

Each skill tells the agent how to write one group of genres: point of view, forms of address, vocabulary, sentence rhythm, structure and mistakes to avoid. A script checks verse rules and common prose problems.

## What it is based on

The guidance draws on **155 sources**: 148 research papers and dissertations, and 7 news articles, interviews and web pages. Most of the papers come from the journals of Ho Chi Minh City University of Education (38), Vietnam National University, Hanoi (23), Hue University (19) and the VJOL journal portal (24).

Authors and works those sources analyse:

| Area | Authors and works |
|---|---|
| Fiction | Nam Cao (*Chí Phèo*), Vũ Trọng Phụng, Nguyễn Công Hoan, Thạch Lam (*Ngày mới*), Tô Hoài (*Dế Mèn phiêu lưu ký*, "Diary of a Cricket"), Thế Lữ, Sơn Nam, Nguyễn Minh Châu, Ma Văn Kháng, Nguyễn Nhật Ánh (*Tôi là Bêtô*), Nguyễn Ngọc Tư (*Cánh đồng bất tận*, "Endless Field") |
| Poetry | Nguyễn Du (*The Tale of Kiều*), Hồ Xuân Hương, Lê Ngọc Hân (*Ai tư vãn*), Nguyễn Khuyến, Tú Xương, Xuân Diệu, Nguyễn Bính, Hàn Mặc Tử, Thanh Thảo |
| Essays and memoir | Nguyễn Tuân (*Cô Tô*), Vũ Bằng, Tô Hoài, Nguyễn Huy Tưởng |
| Stage | Lưu Quang Vũ (*Hồn Trương Ba, da hàng thịt*), Viễn Châu, *chèo*, Bình Định *hát bội* |
| Folk and classical | Folk verse, folk tales, Ê Đê epics, the Mường *mo* chants, *Bình Ngô đại cáo*, *Hoàng Lê nhất thống chí* |
| Translation | Vietnamese versions of *Harry Potter* (by Lý Lan), *The Great Gatsby*, *Gone with the Wind*, *The Little Prince*, *The Vegetarian* |

The skills learn technique from these analyses and do not copy the works; the guides quote only a few short lines to explain a point. The guides also cover other authors, such as Nguyễn Huy Thiệp and Hoàng Phủ Ngọc Tường, mostly from general knowledge; those parts are marked ◇. The full list is in [nguon.md](chung/nguon.md), and the limits are [further down](#sources-and-limits).

## Seven skills

| Skill | What it writes |
|---|---|
| [`van-hoc-truyen`](skills/van-hoc-truyen/SKILL.md) | Short fiction: realist, satirical, romantic, revolutionary, Southern, post-war, school-age, animal tales, flash fiction, romance, horror, detective, science fiction, historical |
| [`van-hoc-tho`](skills/van-hoc-tho/SKILL.md) | Poetry: folk verse (*ca dao*), six-eight verse (*lục bát*), Nôm verse tales, laments, Tang-style regulated verse, *hát nói*, 1930s New Poetry, free verse, long poems, prose poems, children's verse |
| [`van-hoc-ky`](skills/van-hoc-ky/SKILL.md) | Essays, reportage, memoir, diaries, travel writing, personal posts |
| [`van-hoc-san-khau`](skills/van-hoc-san-khau/SKILL.md) | Stage: spoken drama and the sung forms *chèo*, *tuồng*, *cải lương* and *vọng cổ* |
| [`van-hoc-dan-gian-trung-dai`](skills/van-hoc-dan-gian-trung-dai/SKILL.md) | Myths, folk tales, epics, jokes, proverbs, and classical forms such as proclamations, funeral orations and strange tales |
| [`van-hoc-dich`](skills/van-hoc-dich/SKILL.md) | Literary translation into Vietnamese, including names and invented words that no dictionary has |
| [`van-hoc-phe-binh`](skills/van-hoc-phe-binh/SKILL.md) | Criticism, portraits of writers, literary history, studies of custom, philosophical essays |

## Examples

### Without and with the skill

Each prompt was sent word for word to the same model (Claude Opus 5.6) with the same settings, once without the skills installed and once with them. Each side ran exactly once, and the output is printed as it came, with no retries and no edits. The prompts were in Vietnamese and ended with "Output only the piece, no explanation."

Four of the eight pairs are shown here, with notes in English where they help. [All eight are in the Vietnamese README](README.md#không-skill-và-có-skill).

#### Fiction

**Prompt:** Write a short-story passage of about 100 words in a Mekong Delta voice: a mother phones to ask whether her child is coming home for Tết.

| Without the skill | With the skill |
|---|---|
| Điện thoại reo lúc Tư còn lui cui trong xưởng.<br><br>"Tết này bây có dìa hông con?"<br><br>"Dạ… chắc hông má ơi. Vé mắc quá, với lại chủ kêu tăng ca."<br><br>Đầu dây bên kia im re, chỉ nghe tiếng gà cục tác sau hè.<br><br>"Ờ, hông dìa thì thôi, mần ráng giữ sức nghen. Má hỏi chừng vậy thôi hà."<br><br>Rồi má nói lảng qua chuyện nồi thịt kho, chuyện cây mai ba lặt lá hồi rằm, năm nay nụ nhiều dữ lắm.<br><br>"Má gói bánh tét chưa?"<br><br>"Rồi. Có đòn chuối, để dành cho bây đó."<br><br>Tư quẹt mắt, ngó tờ lịch.<br><br>"Má, để con dìa. Trễ gì cũng dìa."<br><br>"Thiệt hông đó? Ông ơi, thằng Tư nó dìa!" | Hăm ba, má gọi. Má hỏi bển mưa hông, rồi khoe con vịt xiêm bữa nay lội hết nổi, mập quá trời mập.<br><br>Tôi nói dạ, chắc Tết này xưởng tăng ca, người ta trả gấp ba lận má.<br><br>Đầu dây bên kia nghe tiếng ghe chạy ngang, xa dần, tắt hẳn. Má nói ờ, gấp ba thì ham chớ. Vậy thôi, để má kêu thằng Út khỏi giăng mùng nhà trên.<br><br>– Giăng chi sớm vậy má?<br><br>– Ờ, thì giăng thử coi có lủng chỗ nào hông.<br><br>Rồi má biểu cúp đi, tốn tiền. Mà má quên bấm tắt. Tôi nghe tiếng dép lẹp xẹp ra sau hè, tiếng má rầy con vịt:<br><br>– Ăn đi, còn lâu mới tới bây. |
| *Mother asks outright. Tư says probably not: tickets are dear and the boss wants overtime. She says never mind, then talks about the braised pork and the apricot tree full of buds. She has saved him a banana rice cake. He wipes his eyes: "Mum, I'm coming. However late, I'm coming." "Really? Husband, Tư is coming home!"* | *Mother calls and boasts how fat the duck has got. I say the factory is paying triple over Tết. She says triple is tempting, and that she will tell Út not to hang the mosquito net in the front room. "Why hang it so early?" "Oh, just to check for holes." She forgets to hang up, and I hear her scolding the duck: "Eat up, it's a long while yet before your turn."* |

#### Poetry

**Prompt:** Write four lines of lục bát (six-eight verse) about a former love getting married.

| Without the skill | With the skill |
|---|---|
| Em đi pháo đỏ rợp đường,<br>Anh về gom lại mùi hương cuối mùa.<br>Câu thề ngày ấy như đùa,<br>Đò sang bến khác, gió lùa bến xưa. | Hôm em xe cưới qua cầu<br>Anh ra tưới nốt giàn trầu trước sân<br>Mẹ anh đếm lá tần ngần<br>Rồi đem biếu hết xóm gần, xóm xa. |
| *You left, red firecrackers covering the road; I came home and gathered the last scent of the season. The vow of those days seems a joke now; the ferry has gone to another landing, and wind blows through the old one.* | *The day your wedding car crossed the bridge, I went out and finished watering the betel vine in the yard. My mother counted the leaves, lost in thought, then gave them all away to the neighbours, near and far.* |

#### Translation

**Prompt:** Translate this passage into Vietnamese: "You're late," said Grandma, not looking up from her knitting. "I know. I'm sorry," I said. "Your soup is cold." She pushed the bowl towards me anyway. It was not cold at all. She must have warmed it three times.

| Without the skill | With the skill |
|---|---|
| – Con về muộn đấy. – Bà nói, mắt vẫn không rời mấy mũi đan.<br><br>– Con biết ạ. Con xin lỗi bà. – Tôi nói.<br><br>– Súp của con nguội rồi.<br><br>Nói vậy nhưng bà vẫn đẩy bát súp về phía tôi. Súp chẳng nguội chút nào. Hẳn là bà đã hâm lại đến ba lần. | "Về muộn thế," bà nói, mắt không rời mấy mũi len đang đan.<br><br>"Cháu biết ạ. Cháu xin lỗi bà."<br><br>"Xúp nguội rồi đấy."<br><br>Nói vậy nhưng bà vẫn đẩy bát xúp về phía tôi. Xúp chẳng nguội chút nào. Chắc bà đã hâm đi hâm lại đến ba lần. |

#### Translating made-up words

**Prompt:** Translate this magical story into Vietnamese, turning the names and words the author made up into Vietnamese as well: "Never feed a Fibberfinch after dark," said Professor Mumblewick. "It repeats every lie you have ever told, and loudly." Tilly hid the cage under her Hushcloak, but it was too late. "I did my homework!" shrieked the bird. "The Sockswallower ate it!" Mumblewick raised his wand. "Dozzle!" he said, and the bird fell asleep, still muttering.

| Without the skill | With the skill |
|---|---|
| "Đừng bao giờ cho chim Sẻ Xạo ăn sau khi trời tối," giáo sư Lẩm Cẩm nói. "Nó sẽ nhắc lại mọi lời nói dối mà trò từng nói, mà còn nhắc thật to nữa."<br><br>Tí Lị vội giấu chiếc lồng dưới tấm Áo Choàng Suỵt, nhưng đã quá muộn.<br><br>"Em làm bài tập rồi mà!" con chim ré lên. "Tại con Ngoạm Tất ăn mất đấy ạ!"<br><br>Giáo sư Lẩm Cẩm giơ đũa phép lên. "Khò khò khì!" ông hô, và con chim lăn ra ngủ, miệng vẫn còn lầm bầm. | – Chớ bao giờ cho Sẻ Ba Xạo ăn sau khi trời tối, – giáo sư Lầm Bầm nói. – Nó sẽ nhắc lại hết những lời nói dối của các con từ trước tới giờ, mà nhắc rõ to.<br><br>Ti Li giấu cái lồng dưới tấm Áo Choàng Nín Khe, nhưng muộn mất rồi.<br><br>– Con làm bài tập rồi mà! – con chim ré lên. – Tại con Nuốt Vớ ăn mất đó!<br><br>Giáo sư Lầm Bầm giơ đũa phép lên.<br><br>– Gật gà gù! – thầy hô, và con chim lăn ra ngủ, miệng vẫn còn lẩm bẩm. |
| *Fibberfinch: Sẻ Xạo, "Fibbing Sparrow". Mumblewick: Lẩm Cẩm, "Doddery". Hushcloak: Áo Choàng Suỵt, "Shh Cloak". Sockswallower: Ngoạm Tất, "Sock Chomper". Dozzle: Khò khò khì, a snoring sound.* | *Fibberfinch: Sẻ Ba Xạo, "Tall-Tale Sparrow". Mumblewick: Lầm Bầm, "Mumble". Hushcloak: Áo Choàng Nín Khe, "Dead-Silent Cloak". Sockswallower: Nuốt Vớ, "Sock Swallower". Dozzle: Gật gà gù, from the word for nodding off.* |

Eight prompts run once each are a sample, not proof that the skills always write better. Read both columns and judge for yourself.

### One scene, three regions

The samples from here on were written for this project and are not taken from any author. The English under each one gives the meaning; the voice is in the Vietnamese. The [Vietnamese README](README.md#ví-dụ) has two styles for every skill.

A mother phones to ask whether her child is coming home for Tết, the Lunar New Year.

**The North** circles the question and leaves the real one for last:

> Mẹ gọi lên, hỏi trên ấy có rét không, rồi hỏi sang giá thịt.
>
> – Thế Tết này… anh có bận lắm không?
>
> – Con chưa biết mẹ ạ.
>
> – Ừ, bận thì thôi. Mẹ hỏi thế thôi, chứ lá dong mẹ trót mua rồi.

*Mother calls, asks if it is cold up there, then moves on to the price of pork. "So this Tết… are you very busy?" "I don't know yet, Mum." "Well, if you're busy, never mind. I'm only asking. It's just that I've already bought the leaves for the rice cakes."*

**The Centre** asks straight out, with love that sounds like scolding:

> Mạ gọi, hỏi liền:
>
> – Tết ni có về không?
>
> – Con chưa biết, mạ ơi.
>
> – Răng mà chưa biết? Về thì nói về, không thì nói không, để mạ khỏi ra ga đứng. Năm ngoái đứng một chặp, gió chi mà gió.
>
> Tôi ngồi im. Năm ngoái tôi có hẹn về mô.

*Mother calls and asks at once: "Coming home this Tết or not?" "I don't know yet, Mum." "How can you not know? If you're coming, say so; if not, say so, and save me standing at the station. Last year I stood there for ages, and what a wind." I kept quiet. Last year I never said I was coming.*

**The Mekong Delta** starts with the duck:

> Má gọi lên, kể con vịt xiêm bữa nay lội qua bên kia rạch rồi hông chịu về.
>
> – Kệ nó đi má, đói bụng thì nó về hà.
>
> – Ừ, má cũng nói vậy. Mà Tết này bây về hông? Má hỏi đặng biết chừng, coi để lại con nào.

*Mother calls to say the Muscovy duck swam across the canal today and won't come back. "Leave it, Mum, it'll come home when it's hungry." "Yes, that's what I said. So are you all coming home this Tết? I'm only asking so I know which one to keep."*

### One sample from each skill

**Fiction**, satire in the manner of the 1930s:

> Cụ cố vừa tắt thở thì cả nhà lập tức trở nên có hiếu. Ông con trưởng, vốn chủ trương bài trừ hủ tục, bèn thuê luôn ba phường kèn: một phường ta, một phường Tây, và một phường để dự bị, phòng khi hai phường kia vì lòng ái quốc mà không chịu thổi chung.

*The moment the old patriarch breathed his last, the whole family became devoted children. The eldest son, a firm opponent of backward customs, hired three funeral bands: one Vietnamese, one Western, and one in reserve, in case the other two should refuse, out of patriotism, to play together.*

**Poetry**, folk verse in six and eight syllables:

> Cau non em bổ làm hai<br>
> Nửa têm đãi khách, nửa hoài đợi anh

*I split the young areca nut in two: half to serve the guests, half kept in vain, waiting for you.*

**Essay**, a wry city column:

> Đàn ông phố tôi ai cũng có một quán trà đá để thất nghiệp ở đấy. Người có việc làm thì thất nghiệp từ năm giờ chiều. Thất nghiệp đàng hoàng, có giờ giấc, vợ biết.

*Every man on my street has an iced-tea stall to be unemployed at. Those with jobs are unemployed from five in the afternoon. Properly unemployed, with regular hours, and with the wife's knowledge.*

**Stage**, spoken drama:

> ANH CẢ: Mẹ, họ trả thêm hai chỉ.<br>
> BÀ TƯ: Trả cho cái cối à?<br>
> ANH CẢ: Cho cả đất, mẹ ạ. Cối thì… họ bảo mẹ giữ.<br>
> BÀ TƯ: *(ngừng chổi)* Giữ. Rồi mẹ đặt nó vào đâu, hả con?

*ELDEST SON: Mother, they've offered two more taels. MRS TƯ: For the stone mortar? ELDEST SON: For the land as well. The mortar… they say you can keep it. MRS TƯ: (stops sweeping) Keep it. And where would I put it, son?*

**Classical prose**, a funeral oration for a fisherman:

> Hỡi ôi! Sóng dữ đêm rằm; đèn chài tắt lửa.<br>
> Nhớ linh xưa: lưới rách vá ban ngày, vá cho kịp con nước; cơm nguội chia ba bát, chia cả phần con mèo.<br>
> Nào hay: thuyền ra tám bạn, sáng về đếm bảy bóng người; mâm dọn tám nơi, tối lại dư một đôi đũa.

*Alas! Rough seas on the full-moon night; the fishing lamp gone out. We remember him: torn nets mended by day, in time for the tide; cold rice shared into three bowls, with a share for the cat. Who could have known: eight men went out, and morning counted seven; the tray was laid for eight, and evening left one pair of chopsticks over.*

**Translation**, naming a magical kettle:

> *"Mind the kettle," said Mrs Thrupp. "It's a Grumbler. Insult it and it sulks for a week."*
>
> – Coi chừng cái ấm đó cưng, – bà Thrupp nói. – Ấm Càm Ràm đó. Chọc nó giận là nó hờn cả tuần.

*"Grumbler" becomes* Ấm Càm Ràm, *literally "the Grumbling Kettle". The Vietnamese word for grumbling has a grumble in its sound.*

**Criticism**, a portrait of a writer:

> Ông sửa bản thảo của người khác bằng bút chì, của mình bằng kéo. Hỏi thì ông bảo chì còn tẩy được, người ta còn giận mình được. Văn ông ngắn dần, càng già càng ngắn, tới cuốn cuối thì mỏng như một lời xin lỗi.

*He edited other people's manuscripts in pencil and his own with scissors. Asked why, he said pencil can be rubbed out, so people can still be angry with him. His prose got shorter with age, until the last book was as thin as an apology.*

## Try it

Open a new session after installing and ask in English or Vietnamese. The agent picks the skill. Say if you want an English translation alongside.

| You have | Try saying |
|---|---|
| A genre | `write a Vietnamese folk tale about a bamboo tree` |
| A period | `write a realist Vietnamese short story set at a market before 1945` |
| A feeling | `tell a Vietnamese village story on New Year's Eve that gets more frightening as it goes` |
| A regional voice | `write in Vietnamese about a mother waiting for her child in the rain, Mekong Delta voice, sad but dry-eyed` |
| A writer you like | `write a Vietnamese short story in the manner of Thạch Lam about a rainy afternoon` |
| A passage to translate | `translate this into Vietnamese and invent Vietnamese names for the made-up words: ...` |

In Claude Code you can also name a skill directly:

```text
/van-hoc-tho write four lines of lục bát about a rice pestle
```

## Install

### Claude Code

You need Node.js. This installs all seven skills:

```bash
npx skills add mtuan1403/van-hoc-viet --skill '*' -g -a claude-code
```

Each skill carries everything it needs, so you can install just one:

```bash
npx skills add mtuan1403/van-hoc-viet --skill van-hoc-tho -g -a claude-code
```

Without Node.js, use git:

```bash
git clone https://github.com/mtuan1403/van-hoc-viet.git && mkdir -p ~/.claude/skills && cp -R van-hoc-viet/skills/* ~/.claude/skills/
```

### Codex, Cursor and other agents

Use the same command and change the last word to `codex`, `cursor` or your agent's name:

```bash
npx skills add mtuan1403/van-hoc-viet --skill '*' -g -a codex
```

### Update and remove

This updates every skill you have installed with `npx skills`, not only this set:

```bash
npx skills update -g
```

Remove one skill:

```bash
npx skills remove van-hoc-tho -g
```

With `-g` a skill is available in every project; without it, only in the current folder. The `npx` commands run [skills](https://github.com/vercel-labs/skills), Vercel's open-source installer. It sends anonymous usage data; put `DISABLE_TELEMETRY=1` in front of a command to turn that off.

## How it works

1. **Choose the guide.** The agent works out the genre, period and region you want, and opens only the guides that piece needs.
2. **Set the voice.** Before writing, it decides who calls whom what, which layer of vocabulary to use, and how long the sentences run.
3. **Write, then reread.** It writes directly in Vietnamese, then checks each sentence, including the mistakes that genre tends to invite.
4. **Run the script.** For verse it checks rhyme and tone. For prose it finds repeated words and sentences that still read like a translation.

Every skill carries three shared references, in Vietnamese: [the language itself](chung/tieng-viet.md) (forms of address, tones, reduplication, particles, regional speech), [prose technique](chung/ky-thuat.md) and [verse rules](chung/tho-luat.md).

### Run the script on its own

It needs Python 3.8 or later and nothing else:

```bash
python3 chung/kiem_tra.py luc-bat bai.txt
```

| Mode | Checks |
|---|---|
| `luc-bat`, `song-that`, `that-ngon` | Syllable count, rhyme and tone pattern for three verse forms; seven-syllable regulated verse also gets line-linking and tonal parallelism |
| `van-xuoi` | For prose: sentence length, overused forms of address, reduplicated words, particles, traces of translation |

Put only the verse lines in the file, without a title. The script guesses reduplicated words by sound, so it sometimes picks up ordinary compounds. Its output is in Vietnamese.

## Sources and limits

[nguon.md](chung/nguon.md) says how far each source was read: 27 for their content, 117 in abstract, conclusion and relevant passages, and 11 only as an abstract or information page.

Anything marked ◇ in the guides is general knowledge that has not been checked against research. Please don't cite it as a finding. Some areas are still thinly sourced, such as *hát nói*, internet poetry and web fiction; the top of the source file lists them.

There is no comparison yet of writing with and without the skills.

A story written "in the manner of Thạch Lam" is just that. If you publish it, please say so, and don't let readers think he wrote it.

The skill files are in Vietnamese. They were written with the help of Claude.

## Contributing

If a sentence sounds off, something is wrong, or you know a better source, please [open an issue](https://github.com/mtuan1403/van-hoc-viet/issues), in English or Vietnamese. For writing problems, include the prompt, the passage you got and what bothered you. Regional voices especially need ears from the region.

```text
skills/     the seven skills; edit genre guides here
chung/      shared parts: language, process, sources, checking script
scripts/    dong_bo.py copies chung/ into every skill
```

Edit shared parts in `chung/`, then copy them into all seven skills:

```bash
python3 scripts/dong_bo.py
```

## License

[MIT](LICENSE). The research and literary works mentioned belong to their authors.
