# van-hoc-viet

Skill cho AI agent viết tiếng Việt theo **văn phong của từng thể loại văn học Việt Nam**. Bạn nêu thể loại, giọng muốn có, hoặc một tác giả, tác phẩm; agent mở đúng hồ sơ văn phong rồi viết bài mới theo lối ấy.

*An agent skill for writing in Vietnamese literary styles, from folk tales and lục bát verse to modern fiction, stage plays and literary translation. Name a genre, author or work and the agent writes a new piece in that style. The skill itself is in Vietnamese.*

## Cài đặt

Với Claude Code (cần Node.js):

```bash
npx skills add mtuan1403/van-hoc-viet -g -a claude-code
```

`-g` cài cho mọi dự án; bỏ `-g` thì chỉ cài vào thư mục hiện tại. Lệnh dùng [skills](https://github.com/vercel-labs/skills), trình cài skill mã nguồn mở của Vercel, có gửi số liệu sử dụng ẩn danh; đặt `DISABLE_TELEMETRY=1` ở đầu lệnh để tắt.

Không có Node.js thì dùng git:

```bash
git clone https://github.com/mtuan1403/van-hoc-viet.git ~/.claude/skills/van-hoc-viet
```

Mở phiên mới sau khi cài. Agent khác đọc được định dạng `SKILL.md` thì chép thư mục này vào nơi agent đó để skill.

## Dùng thử

Gọi bằng thể loại, thời kỳ, cảm giác, hoặc chỉ đề tài; không cần nhớ tên tác giả.

```text
/van-hoc-viet viết một truyện cổ tích về cây tre
/van-hoc-viet làm bốn câu ca dao về cây cau
/van-hoc-viet kể một chuyện làng quê đêm ba mươi Tết, càng đọc càng sợ
/van-hoc-viet viết về mẹ đợi con ngày mưa, giọng miền Tây, buồn mà tỉnh
/van-hoc-viet sửa đoạn này cho bớt giọng văn dịch: ...
```

Muốn đúng một giọng thì nêu tên tác giả hoặc tác phẩm:

```text
/van-hoc-viet viết một truyện ngắn lối Thạch Lam về buổi chiều mưa
```

Chỉ đưa đề tài thì agent tự chọn thể loại và giọng, rồi ghi một dòng cuối bài cho biết đã chọn gì.

Ví dụ đầu ra, cảnh mẹ đợi con theo lối truyện thơ Nôm:

> Mẹ già tựa cửa trông sông\
> Con đi chín hạ, lúa đồng mấy mươi\
> Bữa cơm so đũa đủ người\
> Gió lay cánh cửa, mẹ cười: con đâu

## Thể loại

| Nhóm | Gồm |
|---|---|
| [Dân gian](references/01-dan-gian.md) | Thần thoại, cổ tích, sử thi, truyện thơ dân tộc, truyện cười, ca dao, tục ngữ |
| [Trung đại](references/02-trung-dai.md) | Hịch, cáo, truyền kỳ, truyện thơ Nôm, ngâm khúc, Đường luật, chương hồi |
| [Văn xuôi 1930–1975](references/03-van-xuoi-1930-1975.md) | Hiện thực, trào phúng, lãng mạn, cách mạng, Nam Bộ, phóng sự, tùy bút |
| [Thơ hiện đại](references/04-tho-hien-dai.md) | Thơ mới, kháng chiến, hậu chiến, đương đại, thơ mạng |
| [Hồi ký, nhật ký](references/05-hoi-ky-nhat-ky.md) | Tự truyện, hồi ký, nhật ký chiến tranh |
| [Tiểu thuyết sau 1975](references/06-tieu-thuyet-sau-1975.md) | Hậu chiến, miền Tây, tuổi học trò, kinh dị, trinh thám, lịch sử |
| [Tản văn, du ký](references/07-tan-van-du-ky.md) | Tản văn, tạp văn, du ký |
| [Kịch, sân khấu](references/08-kich-san-khau.md) | Kịch nói, chèo, tuồng, cải lương |
| [Phê bình, khảo cứu](references/09-phe-binh-khao-cuu.md) | Phê bình, văn học sử, phong tục, triết luận |
| [Văn học dịch](references/10-van-hoc-dich.md) | Phương Tây, Trung Hoa, kiếm hiệp, Nhật Bản |

Phần dùng chung: [nền tiếng Việt](references/tieng-viet.md) (xưng hô, thanh điệu, từ láy, tiểu từ, tiếng vùng), [kỹ thuật văn xuôi](references/ky-thuat.md), [luật thơ](references/tho-luat.md).

## Script kiểm tra

Cần Python 3.8 trở lên, không cần cài thêm gì.

```bash
python3 scripts/kiem_tra.py luc-bat bai.txt
```

Các chế độ: `luc-bat`, `song-that`, `that-ngon` (soát vần, bằng trắc, niêm, đối thanh) và `van-xuoi` (độ dài câu, từ láy, tiểu từ, dấu vết văn dịch). Từ láy được đoán theo âm nên có thể lẫn từ ghép.

## Nguồn và giới hạn

[nguon.md](references/nguon.md) liệt kê 89 nguồn được trích, kèm mức đã đọc: 23 bài đọc nội dung, 64 bài đọc tóm tắt, kết luận và đoạn liên quan, 2 bài chỉ đọc tóm tắt. Chỗ đánh dấu ◇ trong hồ sơ là hiểu biết chung, chưa đối chiếu với nghiên cứu; đừng trích như kết quả nghiên cứu.

Nội dung được soạn với sự hỗ trợ của Claude. Thấy chỗ sai hoặc có nguồn tốt hơn, mời mở issue.

Skill mượn kỹ thuật, không chép câu văn. Bài viết ra là "theo văn phong" một tác giả, không phải tác phẩm của tác giả đó.

## Giấy phép

[MIT](LICENSE). Các bài nghiên cứu và tác phẩm được nhắc tới thuộc về tác giả của chúng.
