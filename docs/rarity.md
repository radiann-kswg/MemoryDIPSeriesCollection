# 記憶器 DIP IC のレア度

世界的にほぼすべての人が入手できる場合は、在庫・価格・相場の制約で評価します。生産停止中または再入荷未定では N+・R+・SR+・UR を使います。一部の個人・法人しか入手できない場合は供給状態を問わず LU、世界的に誰も入手できない廃盤は XU です。根拠不足は保留します。[全件の再査定記録](../work-in-progress/2027-01-01_world-rarity.md)を参照してください。

レア度は、国際的に誰がどの条件で対象品を注文できるかを表します。区分と判定の進め方は姉妹の台帳と同じで、[VariousDIPSeriesCollection のレア度](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/docs/rarity.md)と[査定手順](https://github.com/radiann-kswg/VariousDIPSeriesCollection/blob/main/docs/rarity-appraisal.md)を正本にします。値は[列挙定義](../schemas/rarity.enum.json)で検査します。

## 判定表

次の 9 型番の判定は、2027-01-01 に VariousDIPSeriesCollection から移したものです。移管時の判定日と根拠を残し、再査定の結果は全件の対照表に記載しました。28C64 は今回の追加判定です。

| 汎用型番 | 機能 | レア度 | 判定日 | 調べた DIP 品と根拠 |
|---|---|---|---|---|
| 6264 | 64 Kbit SRAM | Normal | 2026-12-17 | Alliance Memory AS6C6264-55PCN、PDIP-28。[注文表](https://www.alliancememory.com/wp-content/uploads/Alliance-Memory_64K_AS6C6264v2.0July2017.pdf#page=12)と [DigiKey](https://www.digikey.jp/ja/products/detail/alliance-memory-inc/AS6C6264-55PCN/4234595)・[Mouser](https://www.mouser.jp/ja/ProductDetail/Alliance-Memory/AS6C6264-55PCN?qs=LD2UibpCYJoQnvGJLyETNg%3D%3D) で通常流通を確認。 |
| 62256 | 256 Kbit SRAM | Normal | 2026-12-17 | Alliance Memory AS6C62256-55PCN、PDIP-28。[注文表](https://www.alliancememory.com/wp-content/uploads/AS6C62256-23-March-2016-rev1.2.pdf#page=12)と [DigiKey](https://www.digikey.jp/en/products/detail/alliance-memory-inc/AS6C62256-55PCN/4234592)・[Mouser](https://www.mouser.jp/ja/ProductDetail/Alliance-Memory/AS6C62256-55PCN?qs=LD2UibpCYJqgbIupMJnGTQ%3D%3D) で通常流通を確認。 |
| 27C010 | 128K語 × 8ビットのOTP EPROM | Abolition(R+) | 2026-12-17 | [Atmel AT27C010-70PU](https://ww1.microchip.com/downloads/cn/DeviceDoc/cn594791.pdf#page=9)（DIP-32）。[Microchip 終了通知 CAAN-08FCZP770](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/8915/CAAN-08FCZP770.pdf#page=1) の対象。 [DigiKey](https://www.digikey.com/en/products/detail/microchip-technology/AT27C010-70PU/1008593) |
| 27C020 | 256K語 × 8ビットのOTP EPROM | Abolition(R+) | 2026-12-17 | [Atmel AT27C020-90PU](https://ww1.microchip.com/downloads/en/DeviceDoc/doc0570.pdf#page=10)（DIP-32）。[Microchip 終了通知 CAAN-08FCZP770](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/8915/CAAN-08FCZP770.pdf#page=1) の対象。 [DigiKey](https://www.digikey.com/en/products/detail/microchip-technology/AT27C020-90PU/1008573) |
| 27C040 | 512K語 × 8ビットのOTP EPROM | Abolition(R+) | 2026-12-17 | [Atmel AT27C040-70PU](https://ww1.microchip.com/downloads/en/DeviceDoc/doc0189.pdf#page=9)（DIP-32）。[Microchip 終了通知 CAAN-08FCZP770](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/8915/CAAN-08FCZP770.pdf#page=1) の対象。 [DigiKey](https://www.digikey.com/en/products/detail/microchip-technology/AT27C040-70PU/1008550) |
| 27C080 | 1M語 × 8ビットのOTP EPROM | Abolition(R+) | 2026-12-17 | [Atmel AT27C080-90PU](https://ww1.microchip.com/downloads/en/DeviceDoc/doc0360.pdf#page=9)（DIP-32）。[Microchip 終了通知 CAAN-08FCZP770](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/8915/CAAN-08FCZP770.pdf#page=1) の対象。 [DigiKey](https://www.digikey.com/en/products/detail/microchip-technology/AT27C080-90PU/1118856) |
| 27C128 | 128KビットUV EPROM | Rare | 2026-12-31 | M27C128A は FDIP28 UV EPROM。Jameco が M27C128A-12F1 併記の複数ブランド品を 1 個から扱い、国内の専門店に富士通 MBM27C128-20 の表示がある。専門流通。出荷メーカーの確約・系列全体の終了は未確認。 [SGS-Thomson 1992年5月 1/8頁・PDF 1頁（検索抜粋）](https://www.eliptor.pl/pub/pdf/ST/M27C128.pdf#page=1)・[Jameco（検索抜粋）](https://www.jameco.com/z/27C128-12-Major-Brands-IC-27C128-12-EPROM-128K-Bit-120ns-CMOS-UV-Erasable-Programmable-ROM_87935.html)・[ブヒエン](https://www.buhieen.com/view/item/000000002531) |
| 27C256 | 32K語 × 8ビットのOTP EPROM | Normal | 2026-12-17 | [Microchip AT27C256R-45PU](https://ww1.microchip.com/downloads/aemDocuments/documents/MPD/ProductDocuments/DataSheets/AT27C256R-256-Kbit-%2832Kx8%29-One-Time-Programmable-Read-Only-Memory-20006674A.pdf#page=20)（DIP-28）。OTP の DIP 品に小口在庫あり。 [DigiKey](https://www.digikey.com/en/products/detail/microchip-technology/AT27C256R-45PU/1118860) |
| 27C512 | 512KビットEPROM | Normal | 2026-12-31 | Microchip AT27C512R は In Production。OTP の AT27C512R-70PU（28P6、PDIP28）を、DigiKey と Mouser が国内向けに 1 個から扱う。UV消去品の供給とは区別。 [Microchip（検索抜粋）](https://www.microchip.com/en-us/product/AT27C512R)・[Atmel 0015P–EPROM–10/11 印刷・PDF 9頁（検索抜粋）](https://ww1.microchip.com/downloads/en/DeviceDoc/doc0015.pdf#page=9)・[DigiKey JP（検索抜粋）](https://www.digikey.jp/ja/products/detail/microchip-technology/AT27C512R-70PU/1008609)・[Mouser JP（検索抜粋）](https://www.mouser.jp/ja/ProductDetail/Microchip-Technology/AT27C512R-70PU?qs=lURXKZrvvXfxaNMm462qBA%3D%3D) |
| 28C64 | 8K語 × 8ビットの並列EEPROM（64 Kbit） | Normal | 2027-01-01 | AT28C64B-15PU。DIP の単品在庫を2系統で確認。現行表示。価格制約は未比較。 [1](https://www.digikey.com/en/products/detail/microchip-technology/AT28C64B-15PU/1008529) [2](https://www.mouser.com/en/ProductDetail/Microchip-Technology/AT28C64B-15PU) |

## 判定の範囲

- **6264 と 62256** は [Alliance Memory の製品カタログ（PDF 24 頁）](https://www.alliancememory.com/wp-content/uploads/Alliance_Selection_Guide_Print_02122026-revised.pdf#page=24)に DIP 品があり、両販売店に小口の取り扱いがあります。旧日立品の製造継続や、端子列間隔が異なる品種の入手性までは確認していません。
- 終了の判定は各行に示した製品が対象です。別のメーカー・速度・外形は個別に確認してください。
- 販売店の表示は判定日の時点のものです。将来の供給や実機での置き換えの可否は保証しません。
