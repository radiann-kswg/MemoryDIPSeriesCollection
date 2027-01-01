# 2027-01-01 VariousDIPSeriesCollection から 9 型番を移した

## 決定（所有者、2027-01-01）

両方の台帳に載っていた 9 型番は、この台帳を正本にする。VariousDIPSeriesCollection からは、サブモジュール `seriesMemory` へのリンクで参照する。

## 対象

6264、62256、27C010、27C020、27C040、27C080、27C128、27C256、27C512。

## 変更

- レア度と判定の根拠を[判定表](../docs/rarity.md)へ移した。値・判定日・調べた製品は変えていない。27C128 と 27C512 の根拠は、取り扱いの有無だけを書く形にした。
- 説明と出典は、7 型番で両方の台帳が同じことを確かめた。27C128 と 27C512 は、向こうでは機能の欄が空で出典も無かったので、この台帳の照合結果をそのまま正本にする。
- `overview/related_ledgers.json` の `Shared`（両方に載る番号）は空になった。
- 検査に、レア度のある型番と判定表の行が 1 対 1 で合うことを足した。生産の状態の項目 `Lifecycle` の検査も、姉妹の台帳と同じものを入れた。この台帳ではまだ使っていない。

6264 の端子列の間隔の比較図は VariousDIPSeriesCollection にある。

## 検査

`python scripts/check_overview.py`（`--crossref` も）、`python scripts/sync_collection.py`、`python -m unittest discover -s scripts`。
