---
title: "다프네"
description: "다프네는 칼날 채찍, 돌격소총을 쓰는 바람 속성 캐릭터로, 1.0 버전에 출시되었다."
appliesTo: "듀엣 나이트 어비스 1.8, 글로벌 서버. 이름과 게임 텍스트는 커밋 cf0dd61f26의 클라이언트 데이터"
caveat: "다프네는 뽑기로 얻는 캐릭터가 아니다: 의뢰 편지로 편지를 얻으면 무료로 얻을 수 있고, 상점에서도 살 수 있다."
lastVerified: 2026-12-10
effectiveDate: "2025-10-28"
aliases:
  - "Daphne"
  - "達芙涅"
  - "达芙涅"
  - "ダフネ"
art:
  - title: "공식 사이트(글로벌판): 캐릭터"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "이미지 파일"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-dfn.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)(영어)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "클라이언트 데이터: 캐릭터(char.data.ts), 커밋 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "클라이언트 5개 언어 텍스트(translations.data.ts), 커밋 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![다프네](/art/characters/daphne.webp)

## 기본 정보

| 항목 | 내용 |
| --- | --- |
| 속성 | 바람 속성 |
| 무기 숙련 | 칼날 채찍, 돌격소총 |
| 역할 | 서포터, 치료 |
| 진영 | 휘페르보레아 제국 |
| 칭호 | 빗속의 사람 |
| 출생지 | 휘페르보레아 제국 |
| 생일 | 5월 8일 |
| 성우(중국어) | 龟娘 |
| 성우(일본어) | 石見舞菜香 |
| 성우(영어) | Fern Deacon |
| 성우(한국어) | 이현진 |
| 출시 버전 | 1.0 (2025-10-28) |
| 획득 방법 | 의뢰 편지의 「편지·다프네」로 무료 획득, 또는 상점에서 구매 |
| 자료와 음성 | [다프네 자료](/ko/profiles/daphne/) |

## 스킬

### 흩뿌려진 비취옥

치료

> 자신이 [흩뿌려진 비취옥] 효과를 획득한다. 효과 지속 기간, 자신 주변 범위에 연금 안개가 생성된다. 자신과 팀원은 지속적으로 HP를 회복하고, 범위 내의 적은 지속적으로 이동 속도가 감소한다.
>
> [흩뿌려진 비취옥] 지속 기간, 매초 [아조트탄] 2발을 획득한다.

### 호척 단련

버프 스킬

> 자신과 팀원에게 치료와 [정화 레시피] 효과를 부여한다. 주위의 적에게 짧은 속박과 [부패 레시피] 효과를 부여한다.
>
> 적용된 아군과 적 대상 총합에 따라 동일한 수량의 [아조트탄]을 획득한다. 최대 12발 획득.

### 아조트탄

패시브

> [아조트탄] 보유 기간에, 자신의 원거리 무기의 발동 확률이 상승한다. [아조트탄]은 최대 30발 보유할 수 있고, 원거리 무기 사격 시마다, 1발의 [아조트탄]을 소모한다.

### 은루 부식

패시브

> [아조트탄] 보유 기간에, 원거리 무기로 대미지를 입힐 시 대상의 [부패 레시피] 지속 대미지를 1회 추가로 입힌다. 결산 배율은 자신의 원거리 무기 발동 확률을 기반으로 한다.

### 격앙

협력

> [협력 동료로 등장할 때에만 적용]
>
> 자신과 팀원의 크리티컬 확률이 상승한다.

## 근원

| 근원 | 내용 |
| --- | --- |
| 근원 1 | [흩뿌려진 비취옥] 지속 기간, 자신과 팀원이 입히는 대미지가 10% 상승한다. |
| 근원 2 | [흩뿌려진 비취옥] 지속 기간, 매초 획득하는 [아조트탄]이 1발까지 증가한다. |
| 근원 3 | [흩뿌려진 비취옥] 레벨+2, [아조트탄] 레벨+1. |
| 근원 4 | [아조트탄] 1발을 소모할 때마다, 자신은 1 정신력을 회복한다. |
| 근원 5 | [호척 단련] 레벨+2, [아조트탄] 레벨+1. |
| 근원 6 | [정화 레시피]를 보유한 대상이 [부패 레시피]를 보유한 대상에게 대미지를 입힐 시, 1단계의 대미지 7% 상승 효과 획득한다. 지속 시간 12초, 최대 3단계 중첩. 해당 효과는 매초 최대 1회 발동한다. |
