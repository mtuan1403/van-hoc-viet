# van-hoc-viet

**Tiếng Việt** · [English](README.en.md)

**Bảy skill giúp AI viết tiếng Việt đúng văn phong từng thể loại**: truyện, thơ, ký, kịch, văn dân gian và trung đại, văn dịch, phê bình. Dùng với Claude Code, Codex, Cursor và các agent hỗ trợ Agent Skills.

[![Giấy phép MIT](https://img.shields.io/badge/gi%E1%BA%A5y%20ph%C3%A9p-MIT-2c2f7c)](LICENSE)

```bash
npx skills add mtuan1403/van-hoc-viet --skill '*' -g -a claude-code
```

[Dựa trên nguồn nào](#dựa-trên-nguồn-nào) · [Bảy skill](#bảy-skill) · [Ví dụ](#ví-dụ) · [Dùng thử](#dùng-thử) · [Cài đặt](#cài-đặt) · [Cách hoạt động](#cách-hoạt-động) · [Nguồn và giới hạn](#nguồn-và-giới-hạn) · [Đóng góp](#đóng-góp)

## Bộ này làm gì

AI viết văn tiếng Việt hay mắc ba lỗi: câu nghe như dịch từ tiếng Anh, nhân vật xưng hô sai quan hệ, và thể loại nào cũng một giọng. Mỗi skill ở đây hướng dẫn agent viết đúng một nhóm thể loại: ngôi kể, xưng hô, vốn từ, nhịp câu, cách dựng bài và lỗi cần tránh. Có script soát luật thơ và lỗi văn xuôi.

## Dựa trên nguồn nào

Hướng dẫn được soạn từ **155 nguồn**: 148 bài nghiên cứu và luận án, 7 bài báo, phỏng vấn và trang web. Phần lớn bài nghiên cứu lấy từ tạp chí của Đại học Sư phạm TP.HCM (38), Đại học Quốc gia Hà Nội (23), Đại học Huế (19) và cổng tạp chí VJOL (24).

Các tác giả và tác phẩm được những nguồn này phân tích:

| Mảng | Tác giả, tác phẩm |
|---|---|
| Truyện | Nam Cao (*Chí Phèo*), Vũ Trọng Phụng, Nguyễn Công Hoan, Thạch Lam (*Ngày mới*), Tô Hoài (*Dế Mèn phiêu lưu ký*), Thế Lữ, Sơn Nam, Nguyễn Minh Châu, Ma Văn Kháng, Nguyễn Nhật Ánh (*Tôi là Bêtô*), Nguyễn Ngọc Tư (*Cánh đồng bất tận*) |
| Thơ | Nguyễn Du (*Truyện Kiều*), Hồ Xuân Hương, Lê Ngọc Hân (*Ai tư vãn*), Nguyễn Khuyến, Tú Xương, Xuân Diệu, Nguyễn Bính, Hàn Mặc Tử, Thanh Thảo |
| Ký | Nguyễn Tuân (*Cô Tô*), Vũ Bằng, Tô Hoài, Nguyễn Huy Tưởng |
| Sân khấu | Lưu Quang Vũ (*Hồn Trương Ba, da hàng thịt*), Viễn Châu, chèo, hát bội Bình Định |
| Dân gian và trung đại | Ca dao, cổ tích, sử thi Ê Đê, Mo Mường, *Bình Ngô đại cáo*, *Hoàng Lê nhất thống chí* |
| Dịch | *Harry Potter* (bản Lý Lan), *Đại gia Gatsby*, *Cuốn theo chiều gió*, *Hoàng tử bé*, *Người ăn chay* |

Skill học kỹ thuật qua các bài phân tích, không chép tác phẩm; hồ sơ chỉ dẫn vài câu ngắn để giải thích. Hồ sơ còn nói tới những tác giả khác, như Nguyễn Huy Thiệp và Hoàng Phủ Ngọc Tường, chủ yếu theo hiểu biết chung; những chỗ đó có dấu ◇. Danh sách đầy đủ ở [nguon.md](chung/nguon.md), giới hạn ở [cuối trang](#nguồn-và-giới-hạn).

## Bảy skill

| Skill | Viết được gì |
|---|---|
| [`van-hoc-truyen`](skills/van-hoc-truyen/SKILL.md) | Truyện ngắn: hiện thực, trào phúng, lãng mạn, cách mạng, Nam Bộ, hậu chiến, tuổi học trò, đồng thoại, cực ngắn, ngôn tình, kinh dị, trinh thám, khoa học viễn tưởng, lịch sử |
| [`van-hoc-tho`](skills/van-hoc-tho/SKILL.md) | Ca dao, lục bát, truyện thơ Nôm, ngâm khúc, Đường luật, hát nói, Thơ mới, thơ tự do, trường ca, thơ văn xuôi, thơ thiếu nhi |
| [`van-hoc-ky`](skills/van-hoc-ky/SKILL.md) | Tản văn, tùy bút, bút ký, phóng sự, hồi ký, nhật ký, du ký, cả bài đăng trên mạng |
| [`van-hoc-san-khau`](skills/van-hoc-san-khau/SKILL.md) | Kịch nói, chèo, tuồng, cải lương, vọng cổ |
| [`van-hoc-dan-gian-trung-dai`](skills/van-hoc-dan-gian-trung-dai/SKILL.md) | Thần thoại, cổ tích, sử thi, truyện cười, tục ngữ, hịch, cáo, văn tế, truyền kỳ, chương hồi |
| [`van-hoc-dich`](skills/van-hoc-dich/SKILL.md) | Bản dịch văn học sang tiếng Việt, kể cả tên riêng và những chữ tác giả tự đặt, tra từ điển không có |
| [`van-hoc-phe-binh`](skills/van-hoc-phe-binh/SKILL.md) | Phê bình, chân dung nhà văn, văn học sử, khảo cứu phong tục, triết luận |

## Ví dụ

Mấy đoạn dưới đây đều viết mới để làm mẫu, không chép của nhà văn nào.

### Một cảnh, ba giọng

Cùng một chuyện: mẹ gọi điện hỏi con Tết có về không.

**Miền Bắc** hỏi vòng, điều muốn nói để tới cuối:

> Mẹ gọi lên, hỏi trên ấy có rét không, rồi hỏi sang giá thịt.
>
> – Thế Tết này… anh có bận lắm không?
>
> – Con chưa biết mẹ ạ.
>
> – Ừ, bận thì thôi. Mẹ hỏi thế thôi, chứ lá dong mẹ trót mua rồi.

**Miền Trung** hỏi thẳng, thương mà nghe như mắng:

> Mạ gọi, hỏi liền:
>
> – Tết ni có về không?
>
> – Con chưa biết, mạ ơi.
>
> – Răng mà chưa biết? Về thì nói về, không thì nói không, để mạ khỏi ra ga đứng. Năm ngoái đứng một chặp, gió chi mà gió.
>
> Tôi ngồi im. Năm ngoái tôi có hẹn về mô.

**Miền Tây** kể chuyện con vịt trước đã:

> Má gọi lên, kể con vịt xiêm bữa nay lội qua bên kia rạch rồi hông chịu về.
>
> – Kệ nó đi má, đói bụng thì nó về hà.
>
> – Ừ, má cũng nói vậy. Mà Tết này bây về hông? Má hỏi đặng biết chừng, coi để lại con nào.

### Mỗi skill hai kiểu

#### Truyện: `van-hoc-truyen`

**Trào phúng trước 1945**

> Cụ cố vừa tắt thở thì cả nhà lập tức trở nên có hiếu. Ông con trưởng, vốn chủ trương bài trừ hủ tục, bèn thuê luôn ba phường kèn: một phường ta, một phường Tây, và một phường để dự bị, phòng khi hai phường kia vì lòng ái quốc mà không chịu thổi chung.

**Kinh dị**

> Nhà bà Cả vẫn thắp đèn đợi con. Mâm cơm có bốn cái bát. Chúng tôi ngồi vào ba. Bà gắp miếng cá, bỏ vào cái bát thứ tư, bảo: "Ăn đi con, nguội." Lát sau tôi nhìn lại. Miếng cá đã gỡ hết xương.

#### Thơ: `van-hoc-tho`

**Ca dao**

> Cau non em bổ làm hai<br>
> Nửa têm đãi khách, nửa hoài đợi anh

**Thơ đương đại**

> Người đàn bà gánh nước đi qua giấc ngủ của làng<br>
> hai thùng nước đựng hai mặt trăng<br>
> chị không biết<br>
> chị chỉ thấy hôm nay nặng hơn hôm qua một chút<br>
> và con đường, lần đầu tiên, tránh sang một bên.

#### Ký: `van-hoc-ky`

**Tùy bút**

> Thác nó không gầm ngay. Thoạt đầu nó hắng giọng, như một ông tuồng già còn đứng sau cánh gà, khạc một tiếng khô, khục một tiếng khàn, rồi mới vén nước bước ra, mặt đá vằn vện, đòi tiền mãi lộ.

**Tạp văn**

> Đàn ông phố tôi ai cũng có một quán trà đá để thất nghiệp ở đấy. Người có việc làm thì thất nghiệp từ năm giờ chiều. Thất nghiệp đàng hoàng, có giờ giấc, vợ biết.

#### Sân khấu: `van-hoc-san-khau`

**Chèo**

> HỀ: *(ra trò)* Dạ, tôi đây! Bẩm các cụ, ai cũng bảo tôi là đứa ở.<br>
> TIẾNG ĐẾ: Thế không phải đứa ở à?<br>
> HỀ: Phải chứ! Nhưng ông chủ tôi ăn của tôi làm ra. Thế thì ông ấy ở với tôi, chứ tôi ở với ai?

**Kịch nói**

> ANH CẢ: Mẹ, họ trả thêm hai chỉ.<br>
> BÀ TƯ: Trả cho cái cối à?<br>
> ANH CẢ: Cho cả đất, mẹ ạ. Cối thì… họ bảo mẹ giữ.<br>
> BÀ TƯ: *(ngừng chổi)* Giữ. Rồi mẹ đặt nó vào đâu, hả con?

#### Dân gian và trung đại: `van-hoc-dan-gian-trung-dai`

**Truyền thuyết**

> Thuở ấy nước chưa có bờ. Có một ông lão không ai biết từ đâu đến, vai vác một bó tre, đi đến đâu cắm tre đến đấy. Tre bén rễ thì nước lùi. Đi hết bó tre, ông lão ngồi xuống nghỉ rồi hóa thành gò. Nay ở đầu làng Vạc vẫn còn gò ấy, dân gọi là gò Ông Ngồi, mùa nước to đến mấy cũng không ngập.

**Văn tế**

> Hỡi ôi! Sóng dữ đêm rằm; đèn chài tắt lửa.<br>
> Nhớ linh xưa: lưới rách vá ban ngày, vá cho kịp con nước; cơm nguội chia ba bát, chia cả phần con mèo.<br>
> Nào hay: thuyền ra tám bạn, sáng về đếm bảy bóng người; mâm dọn tám nơi, tối lại dư một đôi đũa.

#### Dịch: `van-hoc-dich`

**Chế tên cho chữ tác giả tự đặt**

> *"Mind the kettle," said Mrs Thrupp. "It's a Grumbler. Insult it and it sulks for a week."*
>
> – Coi chừng cái ấm đó cưng, – bà Thrupp nói. – Ấm Càm Ràm đó. Chọc nó giận là nó hờn cả tuần.

**Giọng dịch kiếm hiệp**

> Lão ăn mày chẳng buồn ngẩng lên:
>
> – Các hạ rút kiếm chậm mất nửa nhịp.
>
> – Tiền bối chưa nhìn, sao đã biết?
>
> – Lão phu nghe. Kiếm của kẻ muốn giết người thì kêu trước. Kiếm của các hạ… còn đang hỏi.

#### Phê bình: `van-hoc-phe-binh`

**Chân dung văn học**

> Ông sửa bản thảo của người khác bằng bút chì, của mình bằng kéo. Hỏi thì ông bảo chì còn tẩy được, người ta còn giận mình được. Văn ông ngắn dần, càng già càng ngắn, tới cuốn cuối thì mỏng như một lời xin lỗi.

**Khảo cứu phong tục**

> Tục ta, nhà có giỗ thì làng xóm đều biết, dẫu chủ nhà chẳng mời ai. Người đến thì trách sao không báo, người không đến thì trách sao đến mà không hỏi. Thiết tưởng cái tục ấy phiền thì có phiền, nhưng bỏ hẳn đi thì cái ngõ cũng dài ra.

## Dùng thử

Cài xong, mở phiên mới rồi nói điều bạn muốn. Agent tự chọn skill:

| Bạn mới có | Thì nói |
|---|---|
| Một thể loại | `viết một truyện cổ tích về cây tre` |
| Một thời | `viết truyện ngắn hiện thực trước 1945 về một phiên chợ` |
| Một cảm giác | `kể một chuyện làng quê đêm ba mươi Tết, càng đọc càng sợ` |
| Một giọng nói | `viết về mẹ đợi con ngày mưa, giọng miền Tây, buồn mà tỉnh` |
| Một nhà văn mình thích | `viết một truyện ngắn lối Thạch Lam về buổi chiều mưa` |
| Một đoạn tiếng nước ngoài | `dịch đoạn này, chế tên tiếng Việt cho các chữ tác giả tự đặt: ...` |
| Một bản nháp chưa ưng | `sửa đoạn này cho bớt giọng văn dịch: ...` |

Trong Claude Code, muốn gọi đích danh thì gõ tên skill lên đầu:

```text
/van-hoc-tho làm bốn câu lục bát về cái chày giã gạo
```

## Cài đặt

### Claude Code

Máy cần có Node.js. Lệnh này cài cả bảy skill:

```bash
npx skills add mtuan1403/van-hoc-viet --skill '*' -g -a claude-code
```

Cài một skill. Mỗi skill có đủ tài liệu để chạy riêng:

```bash
npx skills add mtuan1403/van-hoc-viet --skill van-hoc-tho -g -a claude-code
```

Không có Node.js thì dùng git:

```bash
git clone https://github.com/mtuan1403/van-hoc-viet.git && mkdir -p ~/.claude/skills && cp -R van-hoc-viet/skills/* ~/.claude/skills/
```

### Codex, Cursor và agent khác

Vẫn lệnh ấy, đổi chữ cuối thành `codex`, `cursor` hoặc tên agent bạn dùng:

```bash
npx skills add mtuan1403/van-hoc-viet --skill '*' -g -a codex
```

### Đã cài bản cũ

Trước đây cả bộ là một skill tên `van-hoc-viet`. Tên ấy bỏ rồi. Gỡ nó đi, xong cài lại bằng lệnh ở trên:

```bash
npx skills remove van-hoc-viet -g
```

### Cập nhật và gỡ

Lệnh cập nhật chạy cho mọi skill bạn từng cài bằng `npx skills`, không riêng bộ này:

```bash
npx skills update -g
```

Gỡ một skill:

```bash
npx skills remove van-hoc-tho -g
```

Có `-g` thì skill dùng được ở mọi dự án, bỏ `-g` thì chỉ trong thư mục đang đứng. Các lệnh `npx` ở đây chạy bằng [skills](https://github.com/vercel-labs/skills), trình cài mã nguồn mở của Vercel. Nó có gửi số liệu sử dụng ẩn danh; không muốn thì thêm `DISABLE_TELEMETRY=1` vào đầu lệnh.

## Cách hoạt động

1. **Chọn hồ sơ.** Agent xem bạn muốn thể loại nào, thời nào, tiếng vùng nào, rồi chỉ mở đúng hồ sơ cần cho bài ấy.
2. **Lấy giọng.** Trước khi viết, agent định trước ai gọi ai bằng gì, dùng lớp từ nào, câu dài hay ngắn.
3. **Viết, rồi đọc lại.** Viết thẳng bằng tiếng Việt, không dịch từ ý tiếng Anh. Xong thì soát từng câu, soát cả những lỗi mà thể loại ấy hay mắc.
4. **Chạy script.** Thơ thì dò vần, dò bằng trắc. Văn xuôi thì tìm chữ lặp và câu nghe như văn dịch.

Skill nào cũng mang theo ba tài liệu nền: [tiếng Việt](chung/tieng-viet.md) (xưng hô, thanh điệu, từ láy, tiểu từ, tiếng vùng), [kỹ thuật văn xuôi](chung/ky-thuat.md) và [luật thơ](chung/tho-luat.md).

### Chạy script riêng

Có sẵn bài thơ, chỉ muốn dò luật thì chạy thẳng script. Cần Python 3.8 trở lên, ngoài ra không phải cài gì:

```bash
python3 chung/kiem_tra.py luc-bat bai.txt
```

| Chế độ | Soát |
|---|---|
| `luc-bat`, `song-that`, `that-ngon` | Số tiếng, vần, bằng trắc; thất ngôn thì thêm niêm và đối thanh |
| `van-xuoi` | Độ dài câu, từ xưng gọi lặp dày, từ láy, tiểu từ, dấu vết văn dịch |

Tệp thơ chỉ để câu thơ, bỏ nhan đề ra. Script đoán từ láy theo âm, nên đôi khi nhận nhầm từ ghép.

## Nguồn và giới hạn

[nguon.md](chung/nguon.md) ghi mức đã đọc của từng nguồn: 27 bài đọc nội dung, 117 bài đọc tóm tắt, kết luận và đoạn liên quan, 11 bài chỉ đọc tóm tắt hoặc trang thông tin.

Chỗ nào trong hồ sơ có dấu ◇ là hiểu biết chung, chưa dò lại với nghiên cứu nào, xin đừng trích như kết quả nghiên cứu. Hát nói, thơ mạng, truyện mạng còn mỏng nguồn; đầu tệp nguồn có ghi đủ các mảng như vậy.

Chưa có kết quả so sánh giữa bài viết có skill và không có skill.

Nhờ viết lối Thạch Lam thì được một truyện *theo văn phong* Thạch Lam. Khi đăng, xin ghi đúng như thế, đừng để người đọc tưởng là văn của ông.

Bộ này được soạn cùng với Claude.

## Đóng góp

Đọc thấy câu nào gượng, chỗ nào sai, hoặc biết nguồn nào tốt hơn, mời bạn [mở issue](https://github.com/mtuan1403/van-hoc-viet/issues). Góp ý về văn thì gửi kèm câu lệnh đã gõ, đoạn văn nhận được và chỗ bạn thấy chưa ổn. Tiếng vùng lại càng cần người vùng ấy nghe giúp.

```text
skills/     bảy skill; hồ sơ thể loại sửa thẳng ở đây
chung/      phần dùng chung: nền tiếng Việt, quy trình, nguồn, script soát
scripts/    dong_bo.py chép chung/ vào từng skill
```

Phần dùng chung thì sửa trong `chung/`, xong chạy lệnh này để chép sang cả bảy skill:

```bash
python3 scripts/dong_bo.py
```

## Giấy phép

[MIT](LICENSE). Các bài nghiên cứu và tác phẩm được nhắc tới thuộc về tác giả của chúng.
