---
title: "헬파이어"
description: "헬파이어는 대검, 핸드 캐논을 쓰는 불 속성 캐릭터로, 1.0 버전에 출시되었다."
appliesTo: "듀엣 나이트 어비스 1.8, 글로벌 서버. 이름과 게임 텍스트는 커밋 cf0dd61f26의 클라이언트 데이터"
caveat: "헬파이어는 뽑기로 얻는 캐릭터가 아니다: 의뢰 편지로 편지를 얻으면 무료로 얻을 수 있고, 상점에서도 살 수 있다."
lastVerified: 2026-12-10
effectiveDate: "2025-10-28"
aliases:
  - "Hellfire"
  - "海爾法"
  - "海尔法"
  - "ヘルファイア"
art:
  - title: "공식 사이트(글로벌판): 캐릭터"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "이미지 파일"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-hef.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)(영어)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "클라이언트 데이터: 캐릭터(char.data.ts), 커밋 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "클라이언트 5개 언어 텍스트(translations.data.ts), 커밋 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![헬파이어](/art/characters/hellfire.webp)

## 기본 정보

| 항목 | 내용 |
| --- | --- |
| 속성 | 불 속성 |
| 무기 숙련 | 대검, 핸드 캐논 |
| 역할 | 딜러 |
| 진영 | 휘페르보레아 제국 |
| 칭호 | 지옥불의 감옥 |
| 출생지 | 휘페르보레아 제국 |
| 생일 | 8월 18일 |
| 성우(중국어) | 云鹤追 |
| 성우(일본어) | 小清水亜美 |
| 성우(영어) | Gabrielle Nellis-Pain |
| 성우(한국어) | 김보나 |
| 출시 버전 | 1.0 (2025-10-28) |
| 획득 방법 | 의뢰 편지의 「편지·헬파이어」로 무료 획득, 또는 상점에서 구매 |
| 자료와 음성 | [헬파이어 자료](/ko/profiles/hellfire/) |

## 스킬

### 타오르는 지옥

버프 스킬

> 자신이 [심판] 효과를 획득한다.

### 절망의 감옥

대미지 스킬

> 자신 주위의 적에게 불 속성 대미지를 입히고 대상을 도발한다.

### 징벌의 결의

패시브

> 최대 HP가 상승하고, HP를 지속적으로 회복한다.

### 죄명 선고

패시브

> 자신이 도발된 적에게 입히는 대미지가 상승한다.

### 무연 화염

협력

> [협력 동료로 등장할 때에만 적용]
>
> 자신과 불 속성 팀원의 공격력이 상승한다.

## 근원

| 근원 | 내용 |
| --- | --- |
| 근원 1 | 자신 주위 6m 범위 내의 적에게 입히는 대미지가 30% 상승한다. |
| 근원 2 | [징벌의 결의]의 HP 지속 회복 효과가 0.4%까지 상승. |
| 근원 3 | [타오르는 지옥] 레벨+2, [징벌의 결의] 레벨+1 |
| 근원 4 | [타오르는 지옥]의 [꿰뚫는 심판] 효과가 1.4초에 최대 1회 발동으로 변경된다. |
| 근원 5 | [절망의 감옥] 레벨+2, [징벌의 결의] 레벨+1 |
| 근원 6 | 다른 팀원이 정신력을 소모해 스킬을 누적 5회 시전할 때마다 [절망의 감옥] 효과를 자동으로 1회 발동한다. 5초마다 최대 1회 발동한다. |
| 근원 7 | [심판] 효과 지속 중, 적에게 스킬 또는 근접 무기 대미지를 가할 때 60% 확률로 대상을 중심으로 [꿰뚫는 심판] 1회를 추가로 발동하고, [죄악 청산] 1단계를 획득한다. 최대 150단계 중첩.<br>HP가 100%일 시 자신에게 최대 HP의 0.1%에 해당하는 대미지 1회를 추가로 입힌다. 효과는 2초당 최대 8회 발동된다.<br>[죄악 청산] 1단계마다 격양이 1%만큼 상승하며, [절망의 감옥] 대미지는 배율이 2%만큼 추가로 상승한다. |
