---
title: "트러플과 헤이즐넛"
description: "트러플과 헤이즐넛은 장병기, 활을 쓰는 바람 속성 캐릭터로, 1.0 버전에 출시되었다."
appliesTo: "듀엣 나이트 어비스 1.8, 글로벌 서버. 이름과 게임 텍스트는 커밋 cf0dd61f26의 클라이언트 데이터"
caveat: "트러플과 헤이즐넛은 뽑기로 얻는 캐릭터가 아니다: 의뢰 편지로 편지를 얻으면 무료로 얻을 수 있고, 상점에서도 살 수 있다."
lastVerified: 2026-12-10
effectiveDate: "2025-10-28"
aliases:
  - "Truffle and Filbert"
  - "松露與榛子"
  - "松露与榛子"
  - "トリュフ&ヘーゼルナッツ"
art:
  - title: "공식 사이트(글로벌판): 캐릭터"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "이미지 파일"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-slyzz.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)(영어)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "클라이언트 데이터: 캐릭터(char.data.ts), 커밋 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "클라이언트 5개 언어 텍스트(translations.data.ts), 커밋 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![트러플과 헤이즐넛](/art/characters/truffle-and-filbert.webp)

## 기본 정보

| 항목 | 내용 |
| --- | --- |
| 속성 | 바람 속성 |
| 무기 숙련 | 장병기, 활 |
| 역할 | 서포터, 치료 |
| 진영 | 엘리시안 교회 |
| 칭호 | 바쁘다 바빠 식량 보급관 |
| 출생지 | 엘리시안 교회 |
| 생일 | 6월 1일 |
| 성우(중국어) | 蔡海婷 |
| 성우(일본어) | 豊崎愛生 |
| 성우(영어) | Lizzie Waterworth-Santo |
| 성우(한국어) | 강새봄 |
| 출시 버전 | 1.0 (2025-10-28) |
| 획득 방법 | 의뢰 편지의 「편지·트러플과 헤이즐넛」로 무료 획득, 또는 상점에서 구매 |
| 자료와 음성 | [트러플과 헤이즐넛 자료](/ko/profiles/truffle-and-filbert/) |

## 스킬

### 가자, 헤이즐넛!

대미지 스킬

> [헤이즐넛]에게 앞으로 돌진하도록 명령하여, 경로상의 적에게 바람 속성 대미지를 입힌다. 장애물에 부딪힐 시 바람 속성 범위 대미지를 입힌다. 스킬 시전 시 자신과 팀원을 치료하고, 입히는 대미지 상승 효과를 부여한다.
>
> [헤이즐넛] 탑승 시, [돌격, 헤이즐넛!]으로 교체된다.

### 먹고 일하자

버프 스킬

> [헤이즐넛]에 탑승하고 [일에 대한 열정]을 100 획득한다. 탑승 중 자신의 이동 속도가 상승하고, 이동 시 경로상의 적에게 바람 속성 대미지를 입힌다.
>
> 탑승 기간 동안 무기로 공격할 수 없고, [헤이즐넛]을 지휘하여 기본 공격할 수 있다. 해당 스킬을 다시 사용할 시, 탑승 상태를 해제하고 [가자, 헤이즐넛!]을 1회 시전한다.

### 바쁘다 바빠 식량 보급관

패시브

> 계속 이동할 시 1초마다 1단계의 [중요 인물] 효과를 획득한다.
>
> [중요 인물]: 입히는 대미지 상승, 받는 대미지 감소. 최대 10회 중첩.

### 식료품 보급

패시브

> 스킬 대미지를 입힐 시 일정 확률로 [탄약 보급 상자] 1개를 생성한다.

### 구구 먹이 찾기

협력

> [협력 동료로 등장할 때에만 적용]
>
> 파티 내에 동일한 속성의 캐릭터가 2명 이상 있을 경우, 자신과 팀원의 필사가 상승한다.

## 근원

| 근원 | 내용 |
| --- | --- |
| 근원 1 | [일에 대한 열정] 감소 속도가 50% 감소한다. |
| 근원 2 | 스킬 시전 시 아군에게 공격력 상승 효과를 부여한다. 수치는 [트러플] 최대 HP의 3%, 최대 300, 지속 시간 10초. |
| 근원 3 | [가자, 헤이즐넛!] 레벨+2, [바쁘다 바빠 식량 보급관] 레벨+1 |
| 근원 4 | [중요 인물]의 최대 중첩 단계가 20단계로 상승하며, [헤이즐넛] 탑승 시작 시 [중요 인물] 20단계를 획득한다. |
| 근원 5 | [먹고 일하자] 레벨+2, [바쁘다 바빠 식량 보급관] 레벨+1 |
| 근원 6 | [활성화된 스멜링 솔트], [정신 집중의 이슬], [탄약 보급 상자] 습득 시 자신이 1단계의 스킬 위력이 45% 상승한다. 최대 3 단계 중첩, 지속 시간 15초. |
