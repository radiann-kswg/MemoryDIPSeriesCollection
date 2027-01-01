<a href="https://github.com/radiann-kswg/LustrousTechnica_Instrument"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/brand/LustrousTechnica-Instrument-light.svg"><img src="docs/brand/LustrousTechnica-Instrument.svg" alt="LustrousTechnica Instrument" width="64" align="right"></picture></a>

# MemoryDIPSeriesCollection

**自作 CPU の主要パーツとしての記憶器 DIP IC の台帳。** SRAM、EEPROM、EPROM、Flash、DRAM など、自作 CPU のプログラムやデータを置く記憶器の DIP IC が対象です。機能、メーカー資料で確かめた実型番と外形、回路の中身を、同じ番号でつなぎます。**[型番一覧を開く](usage/index.md)**

![汎用型番 28C64 から、型番一覧・型番の頁・外形の照合手順・資料の記録・ほかの台帳との相互参照・動かし方を読む structures/ の 6 つへ、同じ型番でたどれる。分類・一覧・型番の頁は overview/ の公開マスターから生成する](docs/design/images/collection_features.png)

## どこから調べるか

| 目的 | 入口 |
|---|---|
| 型番や機能で探す | [型番一覧](usage/index.md) · [分類別 JSON](overview/categories/) · [マスター](overview/memory_dip_series_ic_overview.json) |
| 実型番と外形を照合する | [照合手順](usage/checklist.md) |
| 資料の出典をたどる | [出典・版・SHA-256](datasheets/memory_dip_sources.json) · [収集状況](datasheets/memory_dip_series_ic_datasheet_collection_status.json) |
| 端子の役割と使い方の型を読む | [`structures/`](https://github.com/radiann-kswg/MemoryDIPSeriesStructure)（サブモジュール MemoryDIPSeriesStructure） |
| ほかの台帳にある型番を探す | [相互参照](overview/related_ledgers.json) |

## 収録状況（2027-01-01、最初の版）

| 分類 | 型番 | うち DIP あり |
|---|---:|---:|
| SRAM | 2 | 2 |
| 並列 EEPROM（28C 系） | 1 | 1 |
| EPROM・OTP（27C 系） | 7 | 7 |
| 並列 Flash（29F 系） | 0 | 0 |
| シリアル EEPROM（24C 系） | 0 | 0 |
| シリアル Flash・EEPROM（25 系） | 0 | 0 |
| DRAM | 0 | 0 |
| NVRAM（将来の枠） | 0 | 0 |
| FRAM（将来の枠） | 0 | 0 |
| **合計** | **10** | **10** |

全型番の機能と外形を、メーカー資料で照合しました。照合は代表品についての記録で、所持・実機動作・他社製品との互換性は含みません。レア度は10型番に付いています。28C64 は暫定判定です。

## 型番の読み方

![型番の前半が種類、後ろの数字が容量を表す。62 は SRAM、27C は EPROM、28C は並列 EEPROM。64・128・256・512 は Kbit、010・020・040・080 は 1・2・4・8 Mbit で、1 語は 8 ビット、語の数が 2 倍になるごとに番地の線が 13 本から 20 本まで 1 本ずつ増える。この台帳では 512 までが DIP 28 ピン、010 からが DIP 32 ピン](docs/design/images/part_number.png)

[図の読み方と出典](docs/design/images/README.md)

| 汎用型番 | 用途 | 照合した実型番の例 |
|---|---|---|
| [6264](usage/parts/6264/6264.md) | 8K語 × 8ビットのスタティックRAM（64 Kbit） | Alliance Memory AS6C6264-55PCN |
| [28C64](usage/parts/28C64/28C64.md) | 8K語 × 8ビットの並列EEPROM（64 Kbit） | Microchip AT28C64B-15PU |
| [27C512](usage/parts/27C512/27C512.md) | 64K語 × 8ビットのOTP EPROM（512 Kbit） | Atmel AT27C512R-45PU |

## 対象にしないもの

74 系の番号を持つ RAM・ROM・FIFO（74x189 など）は 7400SeriesCollection が正本で、ここには登録しません。VariousDIPSeriesCollection にあった SRAM と EPROM のうち 9 型番（6264・62256・27C010・27C020・27C040・27C080・27C128・27C256・27C512）は、2027-01-01 にここへ移しました。残りの 6116 と HM65728B は VariousDIPSeriesCollection が正本です。

- [VariousDIPSeriesCollection](https://github.com/radiann-kswg/VariousDIPSeriesCollection) … そのほかの DIP IC
- [7400SeriesCollection](https://github.com/radiann-kswg/7400SeriesCollection) … 74 系
- [4000SeriesCollection](https://github.com/radiann-kswg/4000SeriesCollection) … CMOS 4000 系

## 詳しく

<details>
<summary><b>項目の意味</b></summary>

| 項目 | 意味 |
|---|---|
| `PartNumber` | 汎用型番。1 レコードに 1 つ。 |
| `Category` · `Description` · `Description_JP` | 分類と、英語・日本語の機能説明。 |
| `isDIP` · `Pins` | DIP 品の有無と、DIP のピン数（無ければ `null`）。 |
| `Units` | 1 個に入っている回路の数。 |
| `Verified` | 分類・機能・回路数・外形をメーカー資料で確かめると `true`。 |
| `Rarity` | 小口入手性。未判定は `""`。[レア度](docs/rarity.md)を参照。 |

</details>

<details>
<summary><b>データの更新と検査</b></summary>

Python 3.10 以上で、リポジトリのルートから実行します。標準ライブラリだけで動きます。

```sh
git submodule update --init
python scripts/sync_collection.py --apply
python scripts/check_overview.py
python -m unittest discover -s scripts
```

`python scripts/check_datasheet_sources.py --download` は、登録した資料を取得して SHA-256 を照合します。保存先は Git 管理外です。作業の規則は [AGENTS.md](AGENTS.md)、経緯は[作業記録](work-in-progress/)にあります。

</details>

## ライセンス

リポジトリ本体は [MIT License](LICENSE)。`SOUL.md`（会話用のロールプレイプロンプト）は対象外で、条件は [ROLEPLAY-LICENSE.md](ROLEPLAY-LICENSE.md) にあります。ラストラステクニカ・インストゥルメントのロゴ（[`docs/brand/`](docs/brand/README.md)）も対象外で、[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja) で提供します。概要の図の書体（マルミーニャ・でんきチップ・ヘッドアップデイジー）は SIL OFL 1.1 で、画像に描いただけです。フォントのファイルは含みません。
