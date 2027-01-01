# 2027-01-01 初版の作成

## 目的

自作 CPU の主要パーツとしての記憶器 DIP IC の台帳を、VariousDIPSeriesCollection と同じ骨格で新設する。

## 内容

- マスター 10 型番（DIP あり 10）と出典 12 件。分類ごとの件数は README。
- 端子図か外形の頁は画像で目視した。注文型番の頁は文字の層で位置を確かめ、項目名にそう書いた。
- 6264・62256・27C010・27C020・27C040・27C080・27C256 の説明と出典は VariousDIPSeriesCollection から写した。27C128・27C512・28C64 は今回照合した。
- スクリプトは 2 つの台帳で共通にし、違いは `scripts/ledger_config.py` にまとめた。

## 検査

`python scripts/check_overview.py`（`--crossref` も）、`python scripts/sync_collection.py`、`python -m unittest discover -s scripts`。

## 残課題

- 28C64 のレア度の査定。ほかの 9 型番は [VariousDIPSeriesCollection から移した判定](2027-01-01_moved-from-various.md)。
- 空の分類（29F 系・24C 系・25 系・DRAM）への追加。
- README と型番の読み方の図 → 追加した（[記録](2027-01-01_readme-figures.md)）。
