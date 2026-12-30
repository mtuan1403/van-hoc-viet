# van-hoc-viet

**Skill giúp AI agent viết tiếng Việt đúng văn phong từng thể loại văn học Việt Nam**, từ cổ tích, ca dao, truyện thơ Nôm đến truyện ngắn, kịch và văn dịch.

[![Giấy phép MIT](https://img.shields.io/badge/gi%E1%BA%A5y%20ph%C3%A9p-MIT-2c2f7c)](LICENSE)

```bash
npx skills add mtuan1403/van-hoc-viet -g -a claude-code
```

[Dùng thử](#dùng-thử) · [Thể loại](#thể-loại) · [Cài đặt](#cài-đặt) · [Cách hoạt động](#cách-hoạt-động) · [Nguồn và giới hạn](#nguồn-và-giới-hạn) · [English](#english)

## Ví dụ

Ba đoạn dưới đây trích từ hồ sơ văn phong của skill. Đây là văn viết mới để minh họa, không phải trích tác phẩm.

**Trào phúng trước 1945**

> Cụ cố vừa tắt thở thì cả nhà lập tức trở nên có hiếu. Ông con trưởng, vốn chủ trương bài trừ hủ tục, bèn thuê luôn ba phường kèn: một phường ta, một phường Tây, và một phường để dự bị, phòng khi hai phường kia vì lòng ái quốc mà không chịu thổi chung.

**Truyện ngắn trữ tình**

> Mùi đất ẩm từ dưới gầm chõng bốc lên. Hiên thấy hình như mùi ấy năm ngoái cũng có, vào một tối như tối nay, khi cha còn ở nhà. Chị ngồi yên. Ngoài đường có người đi qua, tiếng guốc xa dần, rồi không nghe thấy nữa.

**Miền Tây**

> Má bỏ đi bữa trời nắng tốt, tốt tới mức cha phơi được hai giạ lúa. Chiều hốt lúa vô, cha nói lúa bữa nay giòn. Tụi tôi cắn thử, ừ, giòn thiệt. Không ai nhắc chuyện còn dư một cái chén.

## Dùng thử

Cài xong, mở phiên mới rồi gõ:

```text
/van-hoc-viet viết một truyện cổ tích về cây tre
```

Không cần nhớ tên tác giả. Gọi bằng cách nào cũng được:

| Bạn có | Câu mẫu |
|---|---|
| Thể loại | `làm bốn câu ca dao về cây cau` |
| Thời kỳ | `viết truyện ngắn hiện thực trước 1945 về một phiên chợ` |
| Cảm giác | `kể một chuyện làng quê đêm ba mươi Tết, càng đọc càng sợ` |
| Giọng và vùng tiếng | `viết về mẹ đợi con ngày mưa, giọng miền Tây, buồn mà tỉnh` |
| Tác giả, tác phẩm | `viết một truyện ngắn lối Thạch Lam về buổi chiều mưa` |
| Một bản nháp | `sửa đoạn này cho bớt giọng văn dịch: ...` |

Chỉ đưa đề tài thì agent tự chọn thể loại và giọng, rồi ghi một dòng cuối bài cho biết đã chọn gì.

## Thể loại

| Nhóm | Gồm |
|---|---|
| [Dân gian](references/01-dan-gian.md) | Thần thoại, cổ tích, sử thi, truyện thơ dân tộc, truyện cười, ca dao, tục ngữ |
| [Trung đại](references/02-trung-dai.md) | Hịch, cáo, văn tế, truyền kỳ, truyện thơ Nôm, ngâm khúc, hát nói, Đường luật, chương hồi |
| [Văn xuôi 1930–1975](references/03-van-xuoi-1930-1975.md) | Hiện thực, trào phúng, lãng mạn, cách mạng, Nam Bộ, phóng sự, tùy bút |
| [Thơ hiện đại](references/04-tho-hien-dai.md) | Thơ mới, kháng chiến, hậu chiến, đương đại, trường ca, thơ văn xuôi, thơ thiếu nhi, thơ mạng |
| [Hồi ký, nhật ký](references/05-hoi-ky-nhat-ky.md) | Tự truyện, hồi ký, nhật ký chiến tranh |
| [Tiểu thuyết sau 1975](references/06-tieu-thuyet-sau-1975.md) | Hậu chiến, miền Tây, tuổi học trò, đồng thoại, truyện cực ngắn, ngôn tình, kinh dị, trinh thám, khoa học viễn tưởng, lịch sử |
| [Tản văn, du ký](references/07-tan-van-du-ky.md) | Tản văn, tạp văn, du ký, tự sự đời thường |
| [Kịch, sân khấu](references/08-kich-san-khau.md) | Kịch nói, chèo, tuồng, cải lương |
| [Phê bình, khảo cứu](references/09-phe-binh-khao-cuu.md) | Phê bình, văn học sử, phong tục, triết luận |
| [Văn học dịch](references/10-van-hoc-dich.md) | Phương Tây, Trung Hoa, kiếm hiệp, Nhật Bản, Harry Potter bản Lý Lan; chế tên và thuật ngữ |

## Cài đặt

### Claude Code

Cần Node.js:

```bash
npx skills add mtuan1403/van-hoc-viet -g -a claude-code
```

Không có Node.js thì dùng git:

```bash
git clone https://github.com/mtuan1403/van-hoc-viet.git ~/.claude/skills/van-hoc-viet
```

### Codex, Cursor và agent khác

Đổi tên agent ở cuối lệnh, ví dụ `codex` hoặc `cursor`:

```bash
npx skills add mtuan1403/van-hoc-viet -g -a codex
```

### Cập nhật và gỡ

```bash
npx skills update van-hoc-viet -g
```

```bash
npx skills remove van-hoc-viet -g
```

`-g` áp dụng cho mọi dự án; bỏ `-g` thì chỉ áp dụng cho thư mục hiện tại. Các lệnh `npx` dùng [skills](https://github.com/vercel-labs/skills), trình cài mã nguồn mở của Vercel, có gửi số liệu sử dụng ẩn danh; đặt `DISABLE_TELEMETRY=1` ở đầu lệnh để tắt.

## Cách hoạt động

1. **Chọn hồ sơ.** Agent xác định thể loại, thời đại và vùng tiếng, rồi chỉ mở những hồ sơ cần cho bài đó.
2. **Lập giọng.** Trước khi viết, agent định cách xưng hô của từng cặp nhân vật, lớp từ và nhịp câu.
3. **Viết và đọc lại.** Agent viết thẳng bằng tiếng Việt, rồi soát từng câu theo năm câu hỏi và mục "Bẫy" của thể loại.
4. **Soát luật.** Thơ được kiểm tra bằng script, không chỉ dựa vào cảm giác của mô hình.

Mọi thể loại dùng chung ba tài liệu: [nền tiếng Việt](references/tieng-viet.md) (xưng hô, thanh điệu, từ láy, tiểu từ, tiếng vùng), [kỹ thuật văn xuôi](references/ky-thuat.md) và [luật thơ](references/tho-luat.md).

### Script kiểm tra

Chạy riêng được, cần Python 3.8 trở lên, không cần cài thêm gì:

```bash
python3 scripts/kiem_tra.py luc-bat bai.txt
```

| Chế độ | Soát |
|---|---|
| `luc-bat`, `song-that`, `that-ngon` | Số tiếng, vần, bằng trắc; thêm niêm và đối thanh cho thất ngôn |
| `van-xuoi` | Độ dài câu, từ láy, tiểu từ, dấu vết văn dịch |

Tệp thơ chỉ gồm các câu thơ, không kèm nhan đề. Từ láy được đoán theo âm nên có thể lẫn từ ghép.

## Nguồn và giới hạn

- **Nguồn.** [nguon.md](references/nguon.md) liệt kê 155 nguồn kèm mức đã đọc: 27 bài đọc nội dung, 117 bài đọc tóm tắt, kết luận và đoạn liên quan, 11 bài chỉ đọc tóm tắt hoặc trang thông tin.
- **Chỗ chưa có nguồn.** Dấu ◇ trong hồ sơ là hiểu biết chung, chưa đối chiếu với nghiên cứu; đừng trích như kết quả nghiên cứu. Các mảng còn mỏng nguồn, như hát nói, thơ mạng và truyện mạng, được ghi ở đầu tệp nguồn.
- **Hiệu quả.** Chưa có kết quả so sánh bài viết có skill và không có skill.
- **Văn phong, không phải tác phẩm.** Skill mượn kỹ thuật và viết câu mới. Hãy ghi bài là "theo văn phong" một tác giả, đừng giới thiệu như văn của chính tác giả đó.
- **Cách soạn.** Nội dung được soạn với sự hỗ trợ của Claude.

## Đóng góp

Thấy chỗ sai, câu văn gượng hoặc có nguồn tốt hơn, mời [mở issue](https://github.com/mtuan1403/van-hoc-viet/issues). Với lỗi văn phong, xin kèm câu lệnh đã dùng, đoạn văn nhận được và lý do nó chưa đúng thể loại.

## English

**An agent skill for writing in Vietnamese literary styles**, from folk tales and lục bát verse to modern fiction, stage plays and literary translation. Name a genre, period, mood, author or work, and the agent writes a new piece in that style. Install it with the command at the top, then ask in English or Vietnamese:

```text
/van-hoc-viet write a Vietnamese folk tale about a bamboo tree
```

It covers ten genre groups, backed by 155 listed sources, and includes a script that checks rhyme and tone rules in verse. The skill files are in Vietnamese. No comparison of its output with and without the skill has been published yet.

## Giấy phép

[MIT](LICENSE). Các bài nghiên cứu và tác phẩm được nhắc tới thuộc về tác giả của chúng.
