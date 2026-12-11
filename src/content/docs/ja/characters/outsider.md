---
title: "アウトサイダー"
description: "アウトサイダーは双剣、デュアルガンを使う風属性のキャラクターで、バージョン 1.0 で実装された。"
appliesTo: "デュエットナイトアビス 1.8、グローバル版。名前とゲームのテキストはコミット cf0dd61f26 のクライアントデータによる"
caveat: "アウトサイダーはガチャで引くキャラクターではない：依頼密書で密書を入手すれば無料で手に入り、ショップでも購入できる。"
lastVerified: 2026-12-10
effectiveDate: "2025-10-28"
aliases:
  - "Outsider"
  - "奧特賽德"
  - "奥特赛德"
  - "아웃사이더"
art:
  - title: "公式サイト（グローバル版）：キャラクター"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "画像ファイル"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-atsd.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)（英語）"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "クライアントデータ：キャラクター（char.data.ts）、コミット cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "クライアントの5言語テキスト（translations.data.ts）、コミット cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![アウトサイダー](/art/characters/outsider.webp)

## 基本情報

| 項目 | 内容 |
| --- | --- |
| 属性 | 風属性 |
| 武器熟練 | 双剣、デュアルガン |
| ロール | ダメージ |
| 陣営 | ノクトボイジャー小隊 |
| 称号 | 異邦人 |
| 出身地 | ヒュペリア帝国 |
| 誕生日 | 4月1日 |
| 声優（中国語） | 李春胤 |
| 声優（日本語） | 古川慎 |
| 声優（英語） | Jamie Hoskin |
| 声優（韓国語） | 표영재 |
| 実装バージョン | 1.0（2025-10-28） |
| 入手方法 | 依頼密書の「密書：アウトサイダー」で無料入手、またはショップで購入 |
| プロファイルとボイス | [アウトサイダーのプロファイル](/ja/profiles/outsider/) |

## スキル

### 隠密

強化スキル

> 「潜行」状態となって、「狩猟」状態を解除する。
>
> 自ら「潜行」状態を解除すると、もしくは「潜行」状態で再び「隠密」を発動する時、2本の「ファングスラスト」を生成し、周囲のランダムな敵を攻撃する

### 襲撃狩り

強化スキル

> すべての「ファングスラスト」を回収し、「狩猟」状態になる。
>
> 1本の「ファングスラスト」を回収するたびに、一定量のHPが失われる。失ったHPが同量の過負荷シールドに転換され、「狩猟」の持続時間が延長される。この効果でHPが失われる場合、HPが1を下回らない。

### 歯には歯を

パッシブ

> ダメージを受ける時、1本の「ファングスラスト」を生成して攻撃元に反撃する。この効果は1秒ごとに1回のみ発動可能。

### 嚙みつく

パッシブ

> 「狩猟」状態ではない場合、近接武器でダメージを与えると、一定確率で1本の「ファングスラスト」を生成して目標を攻撃する。この効果は1秒ごとに1回のみ発動可能。

### Air Dominance

戦友

> 「戦友時のみ発動」
>
> 自身および近くにいる風属性の味方の攻撃力がアップする。

## オリジン

| オリジン | 内容 |
| --- | --- |
| オリジン 1 | 自ら「潜行」状態を解除する時、24秒間武器のクリティカル率が60%アップする。 |
| オリジン 2 | 「歯には歯を」と「嚙みつく」の効果によって「ファングスラスト」を生成する時、50%の確率で追加で1本生成する。 |
| オリジン 3 | 「隠密」レベル+2、「ファングスラスト」レベル+1。 |
| オリジン 4 | 「潜行」状態では、移動速度が35%アップする。 |
| オリジン 5 | 「襲撃狩り」レベル+2、「ファングスラスト」レベル+1。 |
| オリジン 6 | 「狩猟」状態では、20%の風属性追加ダメージを得る。 |
