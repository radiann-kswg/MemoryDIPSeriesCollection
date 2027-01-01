# 概要の図

[README](../../../README.md) の図は、資料を探すための模式図です。ピン配置や定格を決めるときは、型番ページから資料を開いてください。

- 正本ではありません。内容の正本は下の表の「対応する箇所」です。食い違ったら正本を正とし、図を直します。
- 件数とレア度は図に入れていません。変わるたびに図が古くなるためです。

| ファイル | アートボード | 内容 | 対応する箇所 |
|---|---|---|---|
| [collection_features.png](collection_features.png) | `MemoryFeatures` | 汎用型番 28C64 から、`usage/index.md`・`usage/parts/28C64/`・`usage/checklist.md`・`datasheets/`・`overview/related_ledgers.json`・`structures/` へたどれる | `README.md`「どこから調べるか」 |
| [part_number.png](part_number.png) | `MemoryNumber` | 型番の前半（62・27C・28C）で種類を、後ろの数字で容量を読む。容量ごとの語数と番地の線の数、この台帳での DIP のピン数 | `README.md`「型番の読み方」、[型番一覧](../../../usage/index.md) |

書き出し: 2027-01-01。

## 制作と差し替え

- 編集元は Claude Design のキャンバス「MemoryDIPSeriesCollection README 図解」（https://claude.ai/artifact/Ef9esqf2YUCnWygTFnCUeo）です。図を直すときは、アートボードを直してから書き出し直します。PNG を画像編集で直しません。
- PNG は幅 1128 px を 2 倍の解像度で書き出し、64 色に減色しています。
- 見た目は 7400・4000・汎用 DIP の台帳の図と同じ基板風です（基板の緑、白いシルク、金の線、水色の補足）。できることの図では、太い枠が入口の一覧と別リポジトリの資料、破線の枠がデータの出どころです。
- 書体は患者長ひっく（hicc）さんのドット文字で、本文がマルミーニャ（x12y12pxMaruMinya）、型番・信号名・ファイル名がでんきチップ（x8y12pxDenkiChip）、型番の大きい字がヘッドアップデイジー（x14y24pxHeadUpDaisy）です。どれも SIL OFL 1.1。フォントのファイルはこのリポジトリに入れず、画像に描くだけです。
- 図を直すときは、図の中の型番・容量・ピン数と、README の代替テキストを、マスターに照合してください。`part_number.png` の読み方は、この台帳に収録した型番で確かめた範囲です。空の分類（29F 系・24C 系・25 系・DRAM）に型番を足したら、図にも足すかを決めます。
