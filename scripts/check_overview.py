"""公開マスター（overview/）の形・並び・語句を検査する。

使い方:
    python scripts/check_overview.py
    python scripts/check_overview.py --crossref ../../VariousDIPSeriesCollection/overview/various_dip_series_ic_overview.json
"""
import argparse
import json
import re
from pathlib import Path

from ledger_config import CATEGORIES, EXCEPTIONS, OVERVIEW, RELATED, SOURCES

ROOT = Path(__file__).resolve().parents[1]
RARITIES = json.loads((ROOT / "schemas/rarity.enum.json").read_text(encoding="utf-8"))["enum"]
PART_RE = re.compile(r"(?=.*[0-9])[A-Z0-9]+(?:-[A-Z0-9]+)*")
# 74 系・4000 系の番号は各 Collection が正本なので、ここには登録しない
EXCLUDED = re.compile(r"40[0-9]{2,3}|45[0-9]{2}|(?:MC1|CD)4[0-9]{3}[A-Z]*|74[A-Z]+[0-9]+|74[0-9]{2,3}|74x[0-9]+")
# 調達や所持の情報は公開ファイルに書かない
PRIVATE = re.compile(r"[¥￥$]|[0-9]円|在庫|手持ち|所持|購入|価格|単価")


LIFECYCLES = ("現行品", "生産終了", "要再確認")


def sort_key(part):
    return (0, int(part), "") if part.isdigit() else (1, 0, part)


def check(items):
    errors = []
    parts = [item.get("PartNumber", "") for item in items]
    if len(parts) != len(set(parts)):
        errors.append("PartNumber が重複")
    if parts != sorted(parts, key=sort_key):
        errors.append("PartNumber の並びが数字→英数字の順でない")
    for item in items:
        pn = item.get("PartNumber", "")
        if not PART_RE.fullmatch(pn) or EXCLUDED.fullmatch(pn):
            errors.append(f"{pn} 型番の形、または収録範囲を確認")
        if type(item.get("isDIP")) is not bool or type(item.get("Verified")) is not bool:
            errors.append(f"{pn} isDIP と Verified は真偽値")
        if item.get("Category") not in CATEGORIES:
            errors.append(f"{pn} Category が未定義")
        for field in ("Description", "Description_JP"):
            if not isinstance(item.get(field), str) or (item.get("Verified") and not item[field].strip()):
                errors.append(f"{pn} {field} を確認")
        rarity = item.get("Rarity", "missing")
        if rarity != "" and rarity not in RARITIES and not (rarity is None and not item.get("Verified")):
            errors.append(f"{pn} Rarity を確認")
        pins, units = item.get("Pins"), item.get("Units")
        if type(units) is not int or units < 1:
            errors.append(f"{pn} Units は正の整数")
        if item.get("isDIP"):
            if type(pins) is not int or pins < 2 or pins % 2:
                errors.append(f"{pn} Pins は偶数")
        elif pins is not None:
            errors.append(f"{pn} DIP の無い型番の Pins は null")
        if "Lifecycle" in item:
            errors += lifecycle(pn, item["Lifecycle"])
    return errors


def lifecycle(pn, row):
    """生産の状態は、対象の実型番と、日付・文書・URL のそろった根拠を必ず持つ。"""
    errors = []
    if row.get("Status") not in LIFECYCLES or not row.get("Target"):
        errors.append(f"{pn} Lifecycle の Status と Target を確認")
    evidence = row.get("Evidence") or []
    dates = [e.get("Date", "") for e in evidence]
    if not evidence or dates != sorted(dates) or any(
            not re.fullmatch(r"\d{4}(-\d{2}-\d{2})?", e.get("Date", "")) or not e.get("Document") or not e.get("Note")
            or not e.get("Url", "").startswith("https://") for e in evidence):
        errors.append(f"{pn} Lifecycle の Evidence を確認")
    return errors


def crossref(items, other, related):
    """ほかの台帳と同じ番号を持つ行が related_ledgers.json に載っていて、内容が食い違わないかを調べる。"""
    theirs = {row["PartNumber"]: row for row in other}
    listed = {pn for entry in related for pn in entry["Shared"]}
    errors = []
    for item in items:
        row = theirs.get(item["PartNumber"])
        if row is None:
            continue
        if item["PartNumber"] not in listed:
            errors.append(f"{item['PartNumber']} 相互参照の Shared に無い")
        if row.get("Verified"):
            errors += [f"{item['PartNumber']} {field} が不一致" for field in ("Description", "Description_JP", "Units", "Pins")
                       if row.get(field) != item.get(field)]
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--crossref", help="比べる台帳のマスター（JSON）")
    args = parser.parse_args()
    items = json.loads((ROOT / OVERVIEW).read_text(encoding="utf-8"))
    errors = check(items)
    for path in (OVERVIEW, SOURCES, RELATED, EXCEPTIONS):
        target = ROOT / path
        if target.exists():
            errors += [f"{path} に公開しない語: {word}" for word in sorted(set(PRIVATE.findall(target.read_text(encoding="utf-8"))))]
    if args.crossref:
        other = json.loads(Path(args.crossref).read_text(encoding="utf-8"))
        errors += crossref(items, other, json.loads((ROOT / RELATED).read_text(encoding="utf-8")))
    for error in errors:
        print("NG", error)
    print(f"{len(items)} 型番（DIP あり {sum(i['isDIP'] for i in items)}、照合済み {sum(i['Verified'] for i in items)}、"
          f"レア度あり {sum(bool(i['Rarity']) for i in items)}）、エラー {len(errors)} 件")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
