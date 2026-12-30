#!/usr/bin/env python3
"""Chép phần dùng chung trong chung/ vào từng skill, để cài lẻ một skill vẫn chạy.

  python3 scripts/dong_bo.py           chép
  python3 scripts/dong_bo.py --kiem    chỉ soát; mã thoát 1 nếu có tệp lệch hoặc lỗi

Sửa phần chung thì sửa trong chung/, không sửa bản chép trong skills/.
"""
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
CHUNG = GOC / "chung"
NEN = ("tieng-viet.md", "ky-thuat.md", "tho-luat.md")
MA = re.compile(r"\[(\d+)\](?!\()")
MUC_NGUON = re.compile(r"^- \*\*\[(\d+)\]\*\*", re.M)


def loc_nguon(text, dung):
    """Giữ các nguồn được dẫn, bỏ mục trống và danh sách chưa đọc."""
    text = text.split("\n## Luận án nên đọc thêm")[0]
    dong = [d for d in text.splitlines() if not (m := MUC_NGUON.match(d)) or int(m[1]) in dung]
    phan = re.split(r"(?m)^(?=##+ )", "\n".join(dong) + "\n")
    return "\n\n".join([phan[0].strip()] + [p.strip() for p in phan[1:] if MUC_NGUON.search(p)]) + "\n"


def dung_skill(sk):
    """Trả về {đường dẫn: nội dung đúng} của các tệp được sinh ra trong một skill."""
    ra = {sk / "references" / t: (CHUNG / t).read_text(encoding="utf-8") for t in NEN}
    ra[sk / "scripts/kiem_tra.py"] = (CHUNG / "kiem_tra.py").read_text(encoding="utf-8")
    chinh = (sk / "SKILL.md").read_text(encoding="utf-8")
    for khoi in (CHUNG / "khoi").glob("*.md"):
        chinh = re.sub(rf"(<!-- chung:{khoi.stem} -->\n).*?(<!-- /chung:{khoi.stem} -->)",
                       lambda m: m[1] + khoi.read_text(encoding="utf-8") + m[2], chinh, flags=re.S)
    ra[sk / "SKILL.md"] = chinh
    nguon = (CHUNG / "nguon.md").read_text(encoding="utf-8")
    rieng = [p.read_text(encoding="utf-8") for p in (sk / "references").glob("*.md")
             if p.name not in (*NEN, "nguon.md")]
    dung = {int(n) for t in [v for k, v in ra.items() if k.suffix == ".md"] + rieng for n in MA.findall(t)}
    if la := dung - {int(n) for n in MUC_NGUON.findall(nguon)}:
        raise SystemExit(f"{sk.name}: mã nguồn không có trong chung/nguon.md: {sorted(la)}")
    ra[sk / "references/nguon.md"] = loc_nguon(nguon, dung)
    return ra


def soat(sk):
    """Lỗi của một skill sau khi chép: tên, mô tả, liên kết."""
    loi, chinh = [], (sk / "SKILL.md").read_text(encoding="utf-8")
    dau = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", chinh)
    if not dau or dau[1] != sk.name:
        loi.append(f"{sk.name}: name trong SKILL.md phải trùng tên thư mục")
    elif len(dau[2]) > 1024 or ": " in dau[2]:
        loi.append(f"{sk.name}: description dài {len(dau[2])} (tối đa 1024) hoặc chứa “: ”")
    for p in sk.rglob("*.md"):
        for l in re.findall(r"\]\(([^)#:]+)\)", p.read_text(encoding="utf-8")):
            if not (p.parent / l).exists():
                loi.append(f"{p.relative_to(GOC)}: liên kết hỏng {l}")
    return loi


def main(argv):
    if argv not in ([], ["--kiem"]):
        print(__doc__, file=sys.stderr)
        return 2
    loi, skills = [], sorted(p.parent for p in (GOC / "skills").glob("*/SKILL.md"))
    for sk in skills:
        for tep, dung in dung_skill(sk).items():
            if tep.exists() and tep.read_text(encoding="utf-8") == dung:
                continue
            if argv:
                loi.append(f"Lệch: {tep.relative_to(GOC)}")
            else:
                tep.parent.mkdir(parents=True, exist_ok=True)
                tep.write_text(dung, encoding="utf-8")
        loi += soat(sk)
    print(*loi, f"{len(skills)} skill, {len(loi)} lỗi", sep="\n")
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
