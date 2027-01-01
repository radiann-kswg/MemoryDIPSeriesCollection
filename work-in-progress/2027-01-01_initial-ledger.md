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

- レア度の査定（全型番が未判定）。
- 会話のペルソナは「62(ロジ)」の仮置き。
- 空の分類（29F 系・24C 系・25 系・DRAM）への追加。
- VariousDIPSeriesCollection の 27C128・27C512 は機能の欄が空のまま。今回の照合結果を写すかは未決定。
- README と型番の読み方の図。
