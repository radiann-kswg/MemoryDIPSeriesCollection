"""マスターと出典から、分類別の一覧・収集状況・型番別の頁を生成する。既定は差分検査、--apply で更新。"""
import argparse
import json
import re
from datetime import date
from urllib.parse import urldefrag, urlsplit

from check_overview import ROOT, check
from ledger_config import CATEGORIES, EXCEPTIONS, INDEX_TITLE, OVERVIEW, SOURCES, STATUS

SURVEY = {"Manufacturer": "メーカー", "Function": "機能", "KeyPoints": "要点", "Package": "DIP 型番", "Status": "状態"}


def read(path):
    return path.read_text(encoding="utf-8")


def formatted(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def load():
    data = {}
    errors = []
    for path in (OVERVIEW, SOURCES, EXCEPTIONS):
        if path == EXCEPTIONS and not (ROOT / path).exists():
            data[path] = []
            continue
        data[path] = json.loads(read(ROOT / path))
        if read(ROOT / path) != formatted(data[path]):
            errors.append(f"{path} の書式が不一致")
    errors += check(data[OVERVIEW])
    if errors:
        raise ValueError("\n".join(errors))
    for row in data[EXCEPTIONS]:
        for source in row["Sources"]:
            validate_source(source)
    return data[OVERVIEW], validate(data[OVERVIEW], data[SOURCES]), data[EXCEPTIONS]


def validate_source(s):
    for field in ("Manufacturer", "ExactPartNumber", "Package", "DocumentId", "Revision"):
        if not isinstance(s.get(field), str) or not s[field].strip():
            raise ValueError(f"{s.get('ExactPartNumber')} {field} が空")
    name, url, guide = s["ExactPartNumber"], urlsplit(s["Url"]), s["ReadingGuide"]
    if url.scheme != "https" or not url.hostname or not re.fullmatch("[0-9a-f]{64}", s["Sha256"]):
        raise ValueError(f"{name} 出典の URL か SHA-256 を確認")
    date.fromisoformat(s["AccessedOn"])
    if not guide["Note"].strip() or type(guide["Confidence"]) is not int or not 85 <= guide["Confidence"] <= 100:
        raise ValueError(f"{name} 要点と読み取り信頼度を確認")
    if not guide["Pages"] or any(type(n) is not int or n < 1 for n in guide["Pages"].values()):
        raise ValueError(f"{name} PDF のページ番号を確認")


def validate(items, records):
    index, seen = {}, set()
    order = [item["PartNumber"] for item in items]
    for row in records:
        pn = row["PartNumber"]
        if pn not in order or pn in index or not row["Sources"]:
            raise ValueError(f"{pn} 出典の型番が未登録・重複、または空")
        index[pn] = row["Sources"]
        for s in row["Sources"]:
            validate_source(s)
            if s["ExactPartNumber"] in seen:
                raise ValueError(f"{s['ExactPartNumber']} 出典の実型番が重複")
            seen.add(s["ExactPartNumber"])
    for item in items:
        packages = [s["Package"] for s in index.get(item["PartNumber"], [])]
        if item["Verified"] and (f"DIP-{item['Pins']}" not in packages if item["isDIP"] else not packages):
            raise ValueError(f"{item['PartNumber']} 照合済みの外形に対応する出典なし")
    if list(index) != [pn for pn in order if pn in index]:
        raise ValueError("出典をマスターの型番順に並べてください")
    return index


def source_lines(s):
    guide, url = s["ReadingGuide"], urldefrag(s["Url"]).url
    links = []
    for label, n in guide["Pages"].items():
        printed = guide.get("PrintedPages", {}).get(str(n))
        links.append(f"[{label}（PDF {n} 頁{f'、印刷 {printed} 頁' if printed else ''}）]({url}#page={n})")
    return [f"{s['Manufacturer']} **`{s['ExactPartNumber']}`**（{s['Package']}） · [{s['DocumentId']}]({s['Url']})　{s['Revision']}", "",
            " · ".join(links), "", guide["Note"], "", f"参照日 {s['AccessedOn']} · 読み取り信頼度 {guide['Confidence']}%", ""]


def part_page(item, refs):
    pn, dip = item["PartNumber"], f"DIP {item['Pins']} ピン" if item["isDIP"] else "DIP なし"
    page = [f"# {pn}　{item['Description_JP'] or '資料照合未完'}", "",
            f"{dip} · {item['Units']} 回路 · レア度 {item['Rarity'] or '未判定'} · [全型番](../../index.md) · "
            f"[分類別 JSON](../../../overview/categories/{item['Category']}.json) · [照合手順](../../checklist.md)", "",
            item["Description"], "", "## メーカー資料で確かめたこと" if refs else "メーカー資料は未登録です。", ""]
    for s in refs:
        page += source_lines(s)
    if item.get("Variants"):
        page += ["## 完全型番", "", "| 型番 | 外形 | 補足 |", "|---|---|---|"]
        page += [f"| {v['ExactPartNumber']} | {v['Package']} | {v['Note'] or '—'} |" for v in item["Variants"]] + [""]
    if item.get("Lifecycle"):
        life = item["Lifecycle"]
        page += ["## 生産の状態", "", f"**{life['Status']}**　{life['Target']} · 確認日 {life['CheckedOn']}", "", "| 日付 | 文書 | 内容 |", "|---|---|---|"]
        page += [f"| {e['Date']} | [{e['Document']}]({e['Url']}) | {e['Note']} |" for e in life["Evidence"]] + [""]
    if item.get("Survey"):
        survey = item["Survey"]
        page += ["## 調査メモの記載", "", f"{survey['Origin']}の記載を、{survey['CheckedOn']} 時点のまま写したもの。上の照合とは別に扱う。", "",
                 "| 項目 | 記載 |", "|---|---|"]
        page += [f"| {label} | {survey[key] or '—'} |" for key, label in SURVEY.items()] + [""]
        if item.get("SurveyIssue"):
            page += [f"**資料と食い違う所（資料を正とする）**　{item['SurveyIssue']}", ""]
    return "\n".join(page).rstrip() + "\n"


def outputs(items, sources, exceptions):
    usage = [f"# {INDEX_TITLE}", "", "[収録範囲](../README.md) · [照合手順](checklist.md) · [レア度](../docs/rarity.md)", ""]
    for category, label in CATEGORIES.items():
        group = [item for item in items if item["Category"] == category]
        yield f"overview/categories/{category}.json", formatted(group)
        usage += [f"## {label}（{len(group)}）", ""]
        if not group:
            usage += ["収録はまだありません。", ""]
            continue
        usage += ["| 汎用型番 | 機能 | DIP のピン数 | 照合 | 資料の実型番 |", "|---|---|---:|---|---|"]
        usage += [f"| [{i['PartNumber']}](parts/{i['PartNumber']}/{i['PartNumber']}.md) | {i['Description_JP'] or '資料照合未完'} | "
                  f"{i['Pins'] or 'DIP なし'} | {'済み' if i['Verified'] else '未了'} | "
                  f"{'、'.join(s['ExactPartNumber'] for s in sources.get(i['PartNumber'], [])) or '未登録'} |" for i in group] + [""]
    if exceptions:
        usage += ["## 例外候補（未決定）", "", "DIP が無い型番のうち、本体の一覧に入れず別に控えているもの。採否は決めていない。", ""]
        for row in exceptions:
            usage += [f"### {row['PartNumber']}　{row['Description_JP']}", ""]
            for s in row["Sources"]:
                usage += source_lines(s)
    yield "usage/index.md", "\n".join(usage).rstrip() + "\n"
    yield STATUS, formatted([{"PartNumber": i["PartNumber"], "GottenItems_MakerOfDataSheet": {
        s["ExactPartNumber"]: s["Manufacturer"] for s in sources.get(i["PartNumber"], [])}} for i in items])
    for item in items:
        yield f"usage/parts/{item['PartNumber']}/{item['PartNumber']}.md", part_page(item, sources.get(item["PartNumber"], []))


def sync(base, data, apply=False):
    files = dict(outputs(*data))
    stale = [p for p, text in files.items() if not (base / p).exists() or read(base / p) != text]
    for path in stale:
        print("更新" if apply else "要更新", path)
        if apply:
            (base / path).parent.mkdir(parents=True, exist_ok=True)
            (base / path).write_text(files[path], encoding="utf-8", newline="\n")
    found = [*(base / "overview/categories").glob("*.json"), *(p for p in (base / "usage/parts").glob("*/*.md") if p.stem == p.parent.name)]
    extra = [p for p in found if p.relative_to(base).as_posix() not in files]
    for path in extra:
        print("旧生成物を確認してください", path)
    return bool(extra or (stale and not apply))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="生成対象を更新する")
    raise SystemExit(sync(ROOT, load(), parser.parse_args().apply))
