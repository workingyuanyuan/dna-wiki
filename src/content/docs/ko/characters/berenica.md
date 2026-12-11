---
title: "베레니카"
description: "베레니카는 한손검, 쌍권총을 쓰는 어둠 속성 캐릭터로, 1.0 버전에 출시되었다."
appliesTo: "듀엣 나이트 어비스 1.8, 글로벌 서버. 이름과 게임 텍스트는 커밋 cf0dd61f26의 클라이언트 데이터"
caveat: "베레니카는 뽑기로 얻는 캐릭터가 아니다: 의뢰 편지로 편지를 얻으면 무료로 얻을 수 있고, 상점에서도 살 수 있다."
lastVerified: 2026-12-10
effectiveDate: "2025-10-28"
aliases:
  - "Berenica"
  - "貝蕾妮卡"
  - "贝蕾妮卡"
  - "ベレニカ"
art:
  - title: "공식 사이트(글로벌판): 캐릭터"
    url: https://duetnightabyss.dna-panstudio.com/en/index.html#/role
  - title: "이미지 파일"
    url: https://cdnstatic.herogame.com/static/duetnightabyss_gw_1_8/imgs/role/pc/detail/role-blnk.webp
sources:
  - title: "Press release: Duet Night Abyss confirms October 28 global launch (Hero Games)(영어)"
    url: https://www.gamespress.com/Duet-Night-Abyss-confirms-October-28-global-launch-and-brand-new-gamep
  - title: "클라이언트 데이터: 캐릭터(char.data.ts), 커밋 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/char.data.ts
  - title: "클라이언트 5개 언어 텍스트(translations.data.ts), 커밋 cf0dd61f26"
    url: https://github.com/pa001024/dna-builder/blob/cf0dd61f26ad3878a77a01c418651ae96119875b/packages/data/d/translations.data.ts
---

![베레니카](/art/characters/berenica.webp)

## 기본 정보

| 항목 | 내용 |
| --- | --- |
| 속성 | 어둠 속성 |
| 무기 숙련 | 한손검, 쌍권총 |
| 역할 | 딜러 |
| 진영 | 팀 '녹토 보이저' |
| 칭호 | 확실한 미래 |
| 출생지 | 휘페르보레아 제국 |
| 생일 | 1월 1일 |
| 성우(중국어) | 贺文潇 |
| 성우(일본어) | 石川由依 |
| 성우(영어) | Alexandra Guelff |
| 성우(한국어) | 김하영 |
| 출시 버전 | 1.0 (2025-10-28) |
| 획득 방법 | 의뢰 편지의 「편지·베레니카」로 무료 획득, 또는 상점에서 구매 |
| 자료와 음성 | [베레니카 자료](/ko/profiles/berenica/) |

## 스킬

### 잔광

대미지 스킬

> 전방을 향해 돌진하여, 경로상에 어둠 속성 범위 대미지를 4회 입힌다.

### 어둠의 불꽃

버프 스킬

> 근접 무기를 [이미르]로 교체하여 1개의 검기를 날리고, [이미르]로 기본 공격을 할 때 공격 방향으로 검기를 날린다.
>
> [이미르]를 사용하는 동안 자신이 대미지를 받을 시 경직되지 않으며, 정신력이 지속적으로 소모되고, 정신력이 0이 되거나 해당 스킬을 다시 사용하면 [이미르]를 회수한다.

### 회전

패시브

> [잔광]으로 입힌 대미지와 한손검으로 대미지를 입힐 시, 일정 확률로 정신력을 회복한다.

### 잔불

패시브

> [어둠의 불꽃] 시전 후 다음 [잔광]을 시전할 때 정신력을 소모하지 않는다.

### 심장 포식

협력

> [협력 동료로 등장할 때에만 적용]
>
> 자신과 어둠 속성 팀원의 공격력이 상승한다.

## 근원

| 근원 | 내용 |
| --- | --- |
| 근원 1 | 스파이럴 점프와 [잔광] 시전 시, 자신은 1단계의 스킬 효율 8% 상승 효과를 획득한다. 지속 시간 12초, 최대 3단계 중첩. |
| 근원 2 | HP 비율이 자신보다 낮은 대상에게 입히는 대미지 30% 상승. |
| 근원 3 | [잔광] 레벨+2, [회전] 레벨+1 |
| 근원 4 | 자신의 콤보 레벨에 따라 공격이 상승한다. 레벨당 20% 상승. |
| 근원 5 | [어둠의 불꽃] 레벨+2, [회전] 레벨+1 |
| 근원 6 | [어둠의 불꽃] 사용 후, 검기 발동 시 일정 확률로 1개의 검기를 추가로 생성한다. 확률은 [이미르] 발동 확률 속성치의 25%. |
| 근원 7 | [이미르]의 5번째 검기가 대미지를 입힐 때, 대상의 [어둠 속성 혼돈]을 3단계 소모하여 1500%에 해당하는 어둠 속성 오버차지 대미지를 추가로 1회 입힌다. 이는 동조 무기 대미지로 간주된다. 소모에 성공하면 자신은 [요원]을 1단계 획득한다. 지속 시간 10초, 최대 5단계 중첩. 중첩 시 남은 시간이 리셋된다.<br>[요원] 1단계마다 자신의 모든 속성 관통이 10%, 스킬 위력이 25%, 무기 공격 속도가 15%, 무기 발동 확률이 20% 상승한다. |
