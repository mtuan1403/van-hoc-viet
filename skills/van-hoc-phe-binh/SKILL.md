---
name: van-hoc-phe-binh
description: Viết phê bình, khảo cứu và tiểu luận văn học, văn hóa bằng tiếng Việt có văn phong. Dùng khi người dùng muốn viết hoặc sửa bài phê bình, bình thơ, giới thiệu sách, chân dung nhà văn, văn học sử, khảo cứu phong tục, tiểu luận triết học. Also use for English requests for Vietnamese literary criticism or essays on culture.
---

# Phê bình, khảo cứu

Người viết phê bình có giọng riêng nhưng **không được có dữ kiện riêng**. Mọi nhận định phải chỉ được vào một chữ, một câu, một sự việc có thật.

## Bảng chọn

| Người dùng nhắc tới | Hồ sơ |
|---|---|
| Phê bình ấn tượng, phê bình khảo sát, chân dung văn học, văn học sử, văn hóa, phong tục, triết luận | [phe-binh-khao-cuu.md](references/phe-binh-khao-cuu.md) |

## Chốt trước khi viết

1. **Văn bản trong tay**: người dùng đưa tác phẩm, hay chỉ đưa tên. Chỉ có tên thì hỏi xin đoạn cần bình, hoặc tra được nguồn mới trích. Trích theo trí nhớ thì không trích.
2. **Một nhận định** người khác có thể cãi lại.
3. **Ba bằng chứng** từ chính văn bản, mỗi cái chỉ vào chữ cụ thể.
4. **Điều trái với nhận định ấy**: nêu ra và trả lời, đừng giấu.

Năm tháng, tên người, số liệu, lời trích: cái nào chưa kiểm được thì đánh dấu `[cần kiểm]` cho người dùng thấy.

<!-- chung:truoc -->
## Các bước

### 1. Chốt đơn hàng

Xác định: thể loại, thời đại, vùng tiếng (Bắc, Trung, Nam), độ dài, đề tài. Người dùng bỏ trống mục nào thì tự chọn theo hồ sơ thể loại rồi viết luôn. Chỉ hỏi lại khi hai cách hiểu dẫn tới hai bài khác hẳn nhau. Chuyện thật của người dùng (giới thiệu, bài đăng, hồi ký của họ): dùng đúng dữ kiện họ đưa, chỗ thiếu thì hỏi hoặc chừa `[…]`.

Xong khi: chỉ ra được đúng một dòng trong bảng chọn ở trên. Không dòng nào khớp thì thể loại ấy thuộc skill khác: dùng skill `van-hoc-…` hợp hơn nếu có, không có thì chọn dòng gần nhất và nói rõ.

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
<!-- /chung:truoc -->

<!-- chung:doc-lai -->
Đi qua từng câu với năm câu hỏi:

1. Người Việt thời ấy, vùng ấy có nói thế không?
2. Bỏ chủ ngữ, bỏ "một cách", "sự", "việc", "những" thì câu có gọn hơn không?
3. Từ láy này có đúng sắc thái, hay chỉ để trang trí?
4. Chỗ đổi xưng hô có làm người đọc giật mình đúng lúc không?
5. Che tên thể loại đi, người đọc có đoán ra không? Đoán không ra thì quay lại hồ sơ, tăng **cấu trúc câu và điểm nhìn** trước, từ cổ sau.

Xong khi: mọi câu đều đã qua năm câu hỏi và mọi mục "Bẫy" của hồ sơ đều đã soát.
<!-- /chung:doc-lai -->

<!-- chung:sau -->
### 6. Chạy kiểm tra

```bash
python3 scripts/kiem_tra.py luc-bat bai.txt      # hoặc song-that, that-ngon, van-xuoi
```

Lỗi luật thơ thì sửa cho hết, trừ chỗ cố ý phá luật và nói được lý do. Cảnh báo và số liệu văn xuôi chỉ để soi lại bằng tai. Không chạy được script thì tự dò theo [tho-luat.md](references/tho-luat.md).

### 7. Giao bài

Đưa bài trước. Sau đó một dòng nêu những lựa chọn chính (thể loại, giọng, vùng tiếng) để người dùng chỉnh. Chỉ giải thích kỹ thuật khi được hỏi.

## Tên tác giả, pha thể loại

Chỉ có tên tác giả hoặc tác phẩm: tìm tên đó bằng `grep -rn "tên" references/`. Pha hai thể loại: lấy **khung kể** của một bên và **giọng** của bên kia, đọc cả hai hồ sơ.

## Mượn văn phong

Mượn kỹ thuật, viết câu mới. Mọi câu, hình ảnh và nhân vật trong bài phải là của bài này. Khi người dùng nhắc tên một tác giả, trình bày bài là "theo văn phong", để người đọc không tưởng đó là văn của chính tác giả.

Người dùng hỏi một nhận định văn phong dựa vào đâu: xem [nguon.md](references/nguon.md).
<!-- /chung:sau -->
