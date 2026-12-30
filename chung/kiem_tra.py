#!/usr/bin/env python3
"""Soát luật thơ và thống kê văn xuôi tiếng Việt. Chỉ dùng thư viện chuẩn.

  python3 kiem_tra.py luc-bat|song-that|that-ngon|van-xuoi [tệp]   (không có tệp: đọc stdin)
  python3 kiem_tra.py --tu-kiem

Mã thoát: 0 không có lỗi luật, 1 có lỗi luật, 2 đầu vào sai.
"""
import re
import statistics
import sys
import unicodedata
from collections import Counter

DAU = {"\u0300": "huyền", "\u0301": "sắc", "\u0309": "hỏi", "\u0303": "ngã", "\u0323": "nặng"}
BANG = {"ngang", "huyền"}
CAO = {"ngang", "hỏi", "sắc"}
PHU_AM_DAU = ("ngh", "ng", "nh", "ch", "gh", "gi", "kh", "ph", "qu", "th", "tr",
              *"bcdđghklmnprstvx")
AM_CUOI = ("ng", "nh", "ch", "c", "m", "n", "p", "t")
NHOM = {**dict.fromkeys(["i", "ê", "e", "iê"], "trước"),
        **dict.fromkeys(["ư", "ơ", "â", "a", "ă", "ươ"], "giữa"),
        **dict.fromkeys(["u", "ô", "o", "uô"], "sau")}
CHU = re.compile(r"[^\W\d_]+")


def thanh(tieng):
    return next((DAU[c] for c in unicodedata.normalize("NFD", tieng) if c in DAU), "ngang")


def bt(tieng):
    return "B" if thanh(tieng) in BANG else "T"


def tach(tieng):
    """Trả về (phụ âm đầu, âm chính, âm cuối), đã bỏ thanh và âm đệm."""
    s = unicodedata.normalize("NFD", tieng.lower())
    s = unicodedata.normalize("NFC", "".join(c for c in s if c not in DAU))
    dau = next((p for p in PHU_AM_DAU if s.startswith(p)), "")
    van = s[len(dau):]
    if dau == "gi" and not re.match(r"[aăâeêoôơuưy]", van):   # gì, gìn
        dau, van = "g", "i" + van
    elif dau == "gi" and van.startswith("ê"):                 # giếng
        van = "i" + van
    cuoi = next((c for c in AM_CUOI if van.endswith(c)), "")
    chinh = van[:len(van) - len(cuoi)] if cuoi else van
    if re.match(r"o[aăe]|u[âêơy]", chinh):                     # âm đệm
        chinh = chinh[1:]
    if not cuoi and len(chinh) > 1 and chinh[-1] in "iyou":
        ngan = chinh in ("ay", "au")                           # đọc là ă ngắn, khác ai, ao
        cuoi, chinh = ("J" if chinh[-1] in "iy" else "W"), "ă" if ngan else chinh[:-1]
    chinh = {"y": "i", "yê": "iê", "ya": "iê", "ia": "iê", "ua": "uô", "ưa": "ươ"}.get(chinh, chinh)
    return dau, chinh, cuoi


def van(a, b):
    """'chính', 'thông' hoặc None."""
    if bt(a) != bt(b):
        return None
    (_, ca, ka), (_, cb, kb) = tach(a), tach(b)
    if ka != kb:
        return None
    if ca == cb:
        return "chính"
    nhom = lambda c, k: "trước" if c == "a" and k in ("nh", "ch") else NHOM.get(c)
    return "thông" if nhom(ca, ka) and nhom(ca, ka) == nhom(cb, kb) else None


def doc_tho(text):
    text = unicodedata.normalize("NFC", text)
    return [t for t in (CHU.findall(d) for d in text.splitlines()) if t]


class So:
    def __init__(self):
        self.loi, self.nhac = [], []

    def dem(self, i, cau, n):
        if len(cau) != n:
            self.loi.append(f"Câu {i}: có {len(cau)} tiếng, cần {n}")
        return len(cau) == n

    def luat(self, i, cau, vi_tri, mong, chi_nhac=()):
        for v, m in zip(vi_tri, mong):
            if bt(cau[v - 1]) != m:
                (self.nhac if v in chi_nhac else self.loi).append(
                    f"Câu {i}: tiếng {v} “{cau[v - 1]}” là {bt(cau[v - 1])}, luật cần {m}")

    def hiep(self, i, a, j, b):
        if not van(a, b):
            self.loi.append(f"Câu {i} và {j}: “{a}” không vần với “{b}”")


def cap_luc_bat(so, i, luc, bat):
    """Soát một cặp; trả về tiếng cuối câu bát để nối vần."""
    ok_luc, ok_bat = so.dem(i, luc, 6), so.dem(i + 1, bat, 8)
    if ok_luc:
        so.luat(i, luc, (2, 4, 6), "BTB", chi_nhac=(2,))
    if not ok_bat:
        return None
    dan_gian = ok_luc and not van(luc[5], bat[5]) and van(luc[5], bat[3]) and bt(bat[5]) == "T"
    so.luat(i + 1, bat, (2, 4, 6, 8), "TBTB" if dan_gian else "BTBB")
    if dan_gian:
        so.nhac.append(f"Câu {i + 1}: vần ở tiếng 4, biến thể dân gian")
    else:
        if ok_luc:
            so.hiep(i, luc[5], i + 1, bat[5])
        if bt(bat[5]) == bt(bat[7]) == "B" and thanh(bat[5]) == thanh(bat[7]):
            so.loi.append(f"Câu {i + 1}: tiếng 6 và 8 cùng thanh {thanh(bat[5])}, cần một ngang một huyền")
    return bat[7]


def luc_bat(cau):
    so = So()
    if len(cau) % 2:
        so.loi.append("Số câu lẻ: lục bát đi theo cặp 6-8")
    truoc = None
    for k in range(0, len(cau) - 1, 2):
        if truoc and len(cau[k]) == 6:
            so.hiep(k, truoc, k + 1, cau[k][5])
        truoc = cap_luc_bat(so, k + 1, cau[k], cau[k + 1])
    return so


def song_that(cau):
    so = So()
    if len(cau) % 4:
        so.loi.append("Số câu phải chia hết cho 4 (7-7-6-8)")
    truoc = None
    for k in range(0, len(cau) - 3, 4):
        a, b, luc, bat = cau[k:k + 4]
        oa, ob = so.dem(k + 1, a, 7), so.dem(k + 2, b, 7)
        if oa:
            so.luat(k + 1, a, (3, 5, 7), "TBT", chi_nhac=(3,))
            if truoc and not (van(truoc, a[4]) or van(truoc, a[2])):
                so.loi.append(f"Câu {k} và {k + 1}: “{truoc}” không vần với tiếng 5 hay 3 của câu sau")
        if ob:
            so.luat(k + 2, b, (3, 5, 7), "BTB", chi_nhac=(3,))
        if oa and ob:
            so.hiep(k + 1, a[6], k + 2, b[4])
        if ob and len(luc) == 6:
            so.hiep(k + 2, b[6], k + 3, luc[5])
        truoc = cap_luc_bat(so, k + 3, luc, bat)
    return so


def that_ngon(cau):
    so, n = So(), len(cau)
    if n not in (4, 8):
        so.loi.append(f"Có {n} câu: chỉ soát tứ tuyệt (4) và bát cú (8)")
        return so
    if not all([so.dem(i + 1, c, 7) for i, c in enumerate(cau)]):
        return so
    hai = [bt(c[1]) for c in cau]
    for i, c in enumerate(cau):
        if not bt(c[1]) == bt(c[5]) != bt(c[3]):
            so.loi.append(f"Câu {i + 1}: tiếng 2-4-6 là {bt(c[1])}-{bt(c[3])}-{bt(c[5])}, cần B-T-B hoặc T-B-T")
    for i in range(0, n, 2):
        if hai[i] == hai[i + 1]:
            so.loi.append(f"Câu {i + 1} và {i + 2}: thất đối (tiếng 2 cùng thanh)")
        j = (i + 2) % n
        if hai[i + 1] != hai[j]:
            so.loi.append(f"Câu {i + 2} và {j + 1}: thất niêm (tiếng 2 khác thanh)")
    goc = cau[1][6]
    if bt(goc) != "B":
        so.loi.append(f"Câu 2: “{goc}” là vần trắc, Đường luật thường dùng vần bằng")
    for i in range(3, n, 2):
        so.hiep(2, goc, i + 1, cau[i][6])
    if not van(cau[0][6], goc):
        so.nhac.append("Câu 1 không gieo vần (được phép)")
    return so


TIEU_TU = "à ạ ư nhỉ nhé nhá đi đã mà chứ chớ thôi vậy thế hả hở ha nghen hén hí hè cơ đấy đó này rồi".split()
XUNG_HO = ("tôi tao mày ta mình hắn y thị gã lão mụ nó họ chàng nàng anh chị em ông bà cô chú bác cụ con cháu "
           "má tía ba mẹ bố thầy u bu tui qua bậu").split()
VAN_DICH = {"một cách": r"\bmột cách\b", "sự + …": r"\bsự\b(?! (?:thật|thực|tình|đời|nghiệp|việc|cố|kiện|tích)\b)",
            "việc + …": r"\bviệc (?=\w+ \w+)", "được/bị … bởi": r"\b(?:được|bị)\b[^.!?;]{0,40}\bbởi\b",
            "một trong những": r"\bmột trong những\b", "… của anh/cô ấy": r"\bcủa (?:anh|cô|ông|bà) ấy\b"}
KHONG_LAY = set("và là của những các một không cho có thì mà với để từ đến trong ngoài trên dưới".split()) | set(XUNG_HO)


def tu_lay(tieng):
    """shortcut: chỉ đoán theo âm, lẫn cả từ ghép; cần từ điển từ láy nếu muốn số liệu chính xác."""
    ra = Counter()
    for a, b in zip(tieng, tieng[1:]):
        if a in KHONG_LAY or b in KHONG_LAY or (thanh(a) in CAO) != (thanh(b) in CAO):
            continue
        (da, *va), (db, *vb) = tach(a), tach(b)
        if a == b or (da and da == db and va != vb) or (da != db and va == vb and len(a) > 2):
            ra[f"{a} {b}"] += 1
    return ra


def van_xuoi(text):
    text = unicodedata.normalize("NFC", text)
    cau = [c for c in re.split(r"(?:[.!?…]+[\"”’)]*\s+|\n+)", text) if CHU.search(c)]
    if not cau:
        sys.exit("Không có chữ nào để phân tích")
    tieng = [t.lower() for t in CHU.findall(text)]
    dai = [len(CHU.findall(c)) for c in cau]
    cuoi = Counter(t for c in cau if (t := CHU.findall(c)[-1].lower()) in TIEU_TU)
    mo = Counter(" ".join(CHU.findall(c)[:2]).lower() for c in cau if len(CHU.findall(c)) > 2)
    gop = lambda c, n=12: ", ".join(f"{k} ({v})" for k, v in c.most_common(n)) or "không có"
    thap = text.lower()
    lay = tu_lay(tieng)
    print(f"Số câu: {len(cau)}   Số tiếng: {len(tieng)}")
    print(f"Độ dài câu (tiếng): trung bình {statistics.mean(dai):.1f}, ngắn nhất {min(dai)}, "
          f"dài nhất {max(dai)}, độ lệch {statistics.pstdev(dai):.1f}")
    print(f"Câu 1–3 tiếng: {sum(d <= 3 for d in dai) / len(dai):.0%}")
    print(f"Thanh bằng: {sum(bt(t) == 'B' for t in tieng) / len(tieng):.0%}")
    print(f"Có thể là từ láy: {sum(lay.values())} lượt: {gop(lay, 20)}")
    print(f"Tiểu từ cuối câu: {gop(cuoi)}")
    print(f"Từ xưng gọi (đếm theo mặt chữ): {gop(Counter(t for t in tieng if t in XUNG_HO))}")
    if xung := Counter(t for t in tieng if t in XUNG_HO).most_common(1):
        print(f"Từ xưng gọi dày nhất: {xung[0][0]}, {1000 * xung[0][1] / len(tieng):.0f} lần mỗi 1.000 tiếng")
    print(f"Dấu vết văn dịch: {gop(Counter({k: n for k, p in VAN_DICH.items() if (n := len(re.findall(p, thap)))}))}")
    print(f"Kiểu mở câu lặp từ 3 lần: {gop(Counter({k: v for k, v in mo.items() if v > 2}))}")


THO = {"luc-bat": luc_bat, "song-that": song_that, "that-ngon": that_ngon}


def tu_kiem():
    """Dữ liệu là thơ cổ thuộc phạm vi công cộng; mỗi bài đúng phải sạch, mỗi bài phá phải bị bắt."""
    kieu = """Trăm năm trong cõi người ta
Chữ tài chữ mệnh khéo là ghét nhau
Trải qua một cuộc bể dâu
Những điều trông thấy mà đau đớn lòng"""
    chinh_phu = """Thuở trời đất nổi cơn gió bụi
Khách má hồng nhiều nỗi truân chuyên
Xanh kia thăm thẳm từng trên
Vì ai gây dựng cho nên nỗi này"""
    deo_ngang = """Bước tới Đèo Ngang bóng xế tà
Cỏ cây chen đá lá chen hoa
Lom khom dưới núi tiều vài chú
Lác đác bên sông chợ mấy nhà
Nhớ nước đau lòng con quốc quốc
Thương nhà mỏi miệng cái gia gia
Dừng chân đứng lại trời non nước
Một mảnh tình riêng ta với ta"""
    for ten, bai in (("luc-bat", kieu), ("song-that", chinh_phu), ("that-ngon", deo_ngang)):
        assert not THO[ten](doc_tho(bai)).loi, (ten, THO[ten](doc_tho(bai)).loi)
        assert not THO[ten](doc_tho(unicodedata.normalize("NFD", bai))).loi, "NFD"
    assert THO["luc-bat"](doc_tho(kieu.replace("khéo là", "khéo thì"))).loi
    assert THO["luc-bat"](doc_tho(kieu.replace("trong cõi", "trong nhà"))).loi
    assert THO["luc-bat"](doc_tho(kieu.replace("ghét nhau", "ghét nhàu"))).loi
    assert THO["song-that"](doc_tho(chinh_phu.replace("nhiều nỗi", "nhiều lúc"))).loi
    assert THO["that-ngon"](doc_tho(deo_ngang.replace("Cỏ cây", "Cỏ lá"))).loi
    assert tach("giếng")[1:] == tach("tiếng")[1:] and tach("gì") == ("g", "i", "")
    assert tach("quyên")[1:] == tach("chuyên")[1:] == tach("tiên")[1:]
    assert tach("khuya")[1:] == tach("kia")[1:] and tach("hoa")[1:] == tach("ta")[1:]
    assert van("bay", "dài") == "thông" and van("hiên", "phiền") == "chính" and not van("ta", "tá")
    assert "lủi thủi" in tu_lay(["lủi", "thủi"]) and "lững thững" in tu_lay(["lững", "thững"])
    print("Tự kiểm: đạt")


def main(argv):
    if argv == ["--tu-kiem"]:
        return tu_kiem()
    if not 1 <= len(argv) <= 2 or argv[0] not in (*THO, "van-xuoi"):
        print(__doc__, file=sys.stderr)
        return 2
    try:
        text = open(argv[1], encoding="utf-8").read() if len(argv) == 2 else sys.stdin.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Không đọc được tệp: {e}", file=sys.stderr)
        return 2
    if argv[0] == "van-xuoi":
        return van_xuoi(text)
    cau = doc_tho(text)
    if not cau:
        print("Không có câu thơ nào", file=sys.stderr)
        return 2
    so = THO[argv[0]](cau)
    for d in so.loi:
        print("LỖI  ", d)
    for d in so.nhac:
        print("LƯU Ý", d)
    print(f"{len(cau)} câu, {len(so.loi)} lỗi, {len(so.nhac)} lưu ý")
    return 1 if so.loi else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
