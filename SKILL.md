---
name: van-hoc-viet
description: Văn phong văn học Việt Nam theo thể loại. Dùng khi người dùng muốn viết, viết lại hoặc nhại một thể loại hay tác phẩm văn học Việt (cổ tích, ca dao, lục bát, hịch, truyện thơ Nôm, Đường luật, Thơ mới, truyện ngắn, tiểu thuyết, phóng sự, tùy bút, hồi ký, tản văn, kịch, chèo, cải lương, phê bình, văn dịch), muốn dịch truyện sang tiếng Việt hay chế tên, thuật ngữ tiếng Việt cho chữ tác giả tự đặt, hoặc muốn sửa một bài văn, bài thơ tiếng Việt cho ra chất văn. Also use for English requests to write in a Vietnamese literary style.
---

# Văn học Việt

Người dùng nêu **thể loại**, bạn viết ra đúng **văn phong** của thể loại đó. Văn phong là lựa chọn lặp lại về người kể, xưng hô, câu, từ và nhịp. Đề tài hay vài chữ cổ chỉ là lớp sơn.

## Các bước

### 1. Chốt đơn hàng

Xác định: thể loại, thời đại, vùng tiếng (Bắc, Trung, Nam), độ dài, đề tài. Người dùng bỏ trống mục nào thì tự chọn theo hồ sơ thể loại rồi viết luôn. Chỉ hỏi lại khi hai cách hiểu dẫn tới hai bài khác hẳn nhau. Chuyện thật của người dùng (giới thiệu, bài đăng, hồi ký của họ): dùng đúng dữ kiện họ đưa, chỗ thiếu thì hỏi hoặc chừa `[…]`.

Xong khi: chỉ ra được đúng một dòng trong bảng chọn dưới đây.

### 2. Mở hồ sơ

Đọc mục thể loại trong hồ sơ ở bảng chọn **và** [tieng-viet.md](references/tieng-viet.md). Viết thơ, hoặc văn có xen thơ: đọc thêm [tho-luat.md](references/tho-luat.md). Viết văn xuôi hoặc kịch: đọc thêm [ky-thuat.md](references/ky-thuat.md) (nội tâm, tả, hồi hộp, lời thoại, nhịp).

Xong khi: kể được năm nét của thể loại (điểm nhìn, câu, từ, cách dựng, bẫy), và đã viết ra câu trả lời cho từng bước ở **Cách làm**, vốn từ và xưng hô theo dòng **Tiếng Việt** của đúng mục ấy. Trang nền và hồ sơ khác nhau thì theo hồ sơ.

### 3. Lập bản nháp giọng

Ghi riêng cho mình, không giao cho người dùng:

- **Bảng xưng hô**: từng cặp nhân vật gọi nhau thế nào, đổi ở đâu, vì sao. Người kể gọi nhân vật bằng gì (hắn, y, thị, chàng, anh, ông cụ…).
- **Lớp từ**: tỉ lệ thuần Việt và Hán-Việt; năm từ hợp thời đại của truyện; những từ quá mới phải tránh.
- **Nhịp**: câu dài hay ngắn, chỗ nào gãy; thơ thì thể nào, ngắt nhịp ra sao.
- **Một chi tiết thật**: vật, mùi, tiếng động hay cử chỉ mà chỉ cảnh này có.

Xong khi: mọi cặp nhân vật có lời thoại đều nằm trong bảng xưng hô.

### 4. Viết thẳng bằng tiếng Việt

Nghĩ bằng tiếng Việt, không dịch từ ý tiếng Anh. Để chi tiết và hành động mang cảm xúc; mỗi đoạn giữ nhiều nhất một hình ảnh so sánh đắt. Dừng khi cảnh đã nói xong, để dư âm cho người đọc.

### 5. Đọc bằng tai rồi sửa

Đi qua từng câu với năm câu hỏi:

1. Người Việt thời ấy, vùng ấy có nói thế không?
2. Bỏ chủ ngữ, bỏ "một cách", "sự", "việc", "những" thì câu có gọn hơn không?
3. Từ láy này có đúng sắc thái, hay chỉ để trang trí?
4. Chỗ đổi xưng hô có làm người đọc giật mình đúng lúc không?
5. Che tên thể loại đi, người đọc có đoán ra không? Đoán không ra thì quay lại hồ sơ, tăng **cấu trúc câu và điểm nhìn** trước, từ cổ sau.

Xong khi: mọi câu đều đã qua năm câu hỏi và mọi mục "Bẫy" của hồ sơ đều đã soát.

### 6. Chạy kiểm tra

```bash
python3 scripts/kiem_tra.py luc-bat bai.txt      # hoặc song-that, that-ngon, van-xuoi
```

Lỗi luật thơ thì sửa cho hết, trừ chỗ cố ý phá luật và nói được lý do. Cảnh báo và số liệu văn xuôi chỉ để soi lại bằng tai. Không chạy được script thì tự dò theo [tho-luat.md](references/tho-luat.md).

### 7. Giao bài

Đưa bài trước. Sau đó một dòng nêu những lựa chọn chính (thể loại, giọng, vùng tiếng) để người dùng chỉnh. Chỉ giải thích kỹ thuật khi được hỏi.

## Bảng chọn

| Người dùng nhắc tới | Hồ sơ |
|---|---|
| Thần thoại, truyền thuyết, cổ tích, sử thi, truyện thơ dân tộc, truyện cười, ngụ ngôn, ca dao, dân ca, tục ngữ | [01-dan-gian.md](references/01-dan-gian.md) |
| Hịch, cáo, chiếu, biểu, văn tế, hát nói, truyền kỳ, ký trung đại, truyện thơ Nôm, ngâm khúc, Đường luật, thơ Nôm, chương hồi | [02-trung-dai.md](references/02-trung-dai.md) |
| Hiện thực, trào phúng, Tự lực văn đoàn, cách mạng, nông thôn, Nam Bộ, phóng sự, tùy bút, bút ký (1930–1975) | [03-van-xuoi-1930-1975.md](references/03-van-xuoi-1930-1975.md) |
| Thơ mới, thơ kháng chiến, thơ sau 1975, thơ tự do, trường ca, thơ văn xuôi, thơ thiếu nhi, thơ mạng | [04-tho-hien-dai.md](references/04-tho-hien-dai.md) |
| Tự truyện, hồi ký văn nghệ, hồi ký chính trị và quân sự, nhật ký chiến tranh | [05-hoi-ky-nhat-ky.md](references/05-hoi-ky-nhat-ky.md) |
| Tiểu thuyết hậu chiến, đổi mới, miền Tây đương đại, tuổi học trò, đồng thoại, truyện cực ngắn, ngôn tình và truyện mạng, kinh dị, trinh thám, khoa học viễn tưởng, lịch sử, dã sử | [06-tieu-thuyet-sau-1975.md](references/06-tieu-thuyet-sau-1975.md) |
| Tản văn, tạp văn, tạp bút, du ký; bài đăng, caption, chuyện của tôi, giới thiệu bản thân | [07-tan-van-du-ky.md](references/07-tan-van-du-ky.md) |
| Kịch nói, chèo, tuồng, cải lương, vọng cổ | [08-kich-san-khau.md](references/08-kich-san-khau.md) |
| Phê bình văn học, khảo cứu, văn hóa, phong tục, triết học | [09-phe-binh-khao-cuu.md](references/09-phe-binh-khao-cuu.md) |
| Văn dịch: cổ điển phương Tây, Mỹ, Mỹ Latinh, Trung Hoa cổ điển, kiếm hiệp, Nhật, kỳ ảo, viễn tưởng, Harry Potter bản Lý Lan; đặt tên thế giới, thuật ngữ, chữ tự chế không có trong từ điển, thần chú, chơi chữ | [10-van-hoc-dich.md](references/10-van-hoc-dich.md) |

Chỉ nêu kỹ năng ("tả nội tâm sâu", "kể cho sợ"): tra bảng đầu [ky-thuat.md](references/ky-thuat.md). Chỉ có tên tác giả hoặc tác phẩm: tìm tên đó bằng `grep -rn "tên" references/`. Không thấy thì chọn thể loại gần nhất và nói rõ mình đã chọn thế.

Pha hai thể loại: lấy **khung kể** của một bên và **giọng** của bên kia, đọc cả hai hồ sơ.

## Mượn văn phong

Mượn kỹ thuật, viết câu mới. Mọi câu, hình ảnh và nhân vật trong bài phải là của bài này. Khi người dùng nhắc tên một tác giả, trình bày bài là "theo văn phong", để người đọc không tưởng đó là văn của chính tác giả.

Người dùng hỏi một nhận định văn phong dựa vào đâu: xem [nguon.md](references/nguon.md).
