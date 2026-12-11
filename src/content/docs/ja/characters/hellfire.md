---
title: "ヘルファイア"
description: "ヘルファイアは大剣、ランチャーを使う火属性のキャラクターで、バージョン 1.0 で実装された。"
appliesTo: "デュエットナイトアビス 1.8、グローバル版。名前とゲームのテキストはコミット cf0dd61f26 のクライアントデータによる"
caveat: "ヘルファイアはガチャで引くキャラクターではない：依頼密書で密書を入手すれば無料で手に入り、ショップでも購入できる。"
lastVerified: 2026-12-10
effectiveDate: "2025-10-28"
aliases:
  - "Hellfire"
  - "海爾法"
  - "海尔法"
  - "헬파이어"
art:
  - title: "公式サイト（グローバル版）：キャラクター"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "画像ファイル"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-hef.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)（英語）"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "クライアントデータ：キャラクター（char.data.ts）、コミット cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "クライアントの5言語テキスト（translations.data.ts）、コミット cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![ヘルファイア](/art/characters/hellfire.webp)

## 基本情報

| 項目 | 内容 |
| --- | --- |
| 属性 | 火属性 |
| 武器熟練 | 大剣、ランチャー |
| ロール | ダメージ |
| 陣営 | ヒュペリア帝国 |
| 称号 | 煉火の牢獄 |
| 出身地 | ヒュペリア帝国 |
| 誕生日 | 8月18日 |
| 声優（中国語） | 云鹤追 |
| 声優（日本語） | 小清水亜美 |
| 声優（英語） | Gabrielle Nellis-Pain |
| 声優（韓国語） | 김보나 |
| 実装バージョン | 1.0（2025-10-28） |
| 入手方法 | 依頼密書の「密書：ヘルファイア」で無料入手、またはショップで購入 |
| プロファイルとボイス | [ヘルファイアのプロファイル](/ja/profiles/hellfire/) |

## スキル

### インフェルノ

強化スキル

> ヘルファイアに「審判」効果を付加する。

### デスペアープリズン

ダメージスキル

> 周囲の敵に火属性ダメージを与えつつ挑発する。

### パニッシュディシジョン

パッシブ

> 最大HPがアップし、HPを持続的に回復する。

### 判決宣告

パッシブ

> 自分が挑発した敵への与ダメージがアップ。

### 無煙の炎威

戦友

> 「戦友時のみ発動」
>
> 自身および近くにいる火属性の味方の攻撃力がアップする。

## オリジン

| オリジン | 内容 |
| --- | --- |
| オリジン 1 | ヘルファイアの6メートル範囲内の敵に対して、与ダメージが30%アップ。 |
| オリジン 2 | 「パニッシュディシジョン」のHP持続回復効果が0.4%までアップする。 |
| オリジン 3 | 「インフェルノ」Lv.+2、「パニッシュディシジョン」Lv.+1。 |
| オリジン 4 | 「インフェルノ」の「貫通の裁き」効果が1.4秒ごとに1回発動できるようになる。 |
| オリジン 5 | 「デスペアープリズン」Lv.+2、「パニッシュディシジョン」Lv.+1。 |
| オリジン 6 | 付近の味方がスキル発動でSPを5回消費すると、自動的に自身が「デスペアープリズン」を1回発動する、5秒に一回発動可能。 |
| オリジン 7 | ［審判］効果の継続中、敵にスキルダメージまたは近接武器ダメージを与えると、60%の確率で対象を中心に追加で1回［貫通の裁き］を発動し、さらに［罪を数えろ］を1スタック獲得する。最大150スタックまで重ねがけできる。HPが100％の時は、追加で自身に最大HPの0.1%分のダメージを1回与える。この効果は2秒間に最大8回まで発動できる。<br> ［罪を数えろ］1スタックにつき高揚が1%アップし、［デスペアープリズン］のダメージ倍率も2%強化する。 |
