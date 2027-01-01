# 2027-01-01 README の概要の図

## 目的

README に、台帳の入口と型番の読み方を示す概要の図を足す（所有者の依頼、2027-01-01）。体裁は VariousDIPSeriesCollection・K155SeriesCollection の README の図にそろえる。

## 内容

- `docs/design/images/` に 2 枚（`collection_features.png`・`part_number.png`）と、図の一覧 `README.md` を置いた。
- 編集元は Claude Design のキャンバス「MemoryDIPSeriesCollection README 図解」。URL は `docs/design/images/README.md` と `CLAUDE.md` にある。
- 図の中の型番・分類・容量・語数・ピン数は、マスターと型番の頁に照合した。件数とレア度は図に入れていない。
- 姉妹の台帳（MCPAndAnalogDIPSeriesCollection）にも同じ形で足した。`scripts/` は変えていない。

## 検査

`python scripts/check_overview.py`（`--crossref` も）、`python scripts/sync_collection.py`、`python -m unittest discover -s scripts`。

## 残課題

- 空の分類（29F 系・24C 系・25 系・DRAM）に型番を足したら、`part_number.png` にも足すかを決める。
