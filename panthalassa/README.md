# 판타랏사 · 심연 함대 (Panthalassa: Abyssal Fleet)

심해 SF 액션 로그라이트. 뱀서라이크의 실시간 자동 사격·성장에 FTL식 하드포인트/리액터,
그리고 **디아블로 2 스킬 트리 규모의 숙련 트리**를 얹었다.

- 실행: `panthalassa/index.html` (에셋은 `panthalassa/assets/` 폴더를 함께 두고 HTTP로 열 것)
- 배포: https://guystyle.github.io/panthalassa/

## 조작

| 입력 | 동작 |
|---|---|
| WASD / 방향키 / 화면 드래그 | 모함 이동 |
| SPACE / 하단 스킬 버튼 | 진영 스킬 |
| TAB | 전술 도크 (하드포인트 · 리액터 · 함대 설계 · 무장고) |
| 1 · 2 · 3 | 프리셋 아군 유닛 즉시 생산 |
| K | 숙련 트리 (전투 중에도 열람·투자) |
| ESC | 일시정지 |

## 시스템

### 1) 숙련 트리 — 디아블로 2 정도의 복잡도
- 3계열 **선체 / 무장 / 편대**, 계열당 6~7노드, 총 19노드.
- 노드당 `0/2` ~ `0/4` 투자, 선행 노드가 있으면 연결선이 트리 위에 그려진다.
- 레벨 업마다 숙련 포인트 1(+5레벨 단위 보너스 1). 포인트는 **회수(리셋)** 가능.
- **진화 노드**(◆)는 두 선행 노드를 요구하고, 조건을 채우면 금색으로 열린다.
  - `심연 장갑` — 최대 선체 +25% · 받는 피해 -10% · 스킬 쿨 -15%
  - `에딜륨 스파이크` — 관통 무기 명중 시 60 반경 폭발
  - `편대 진화` — 아군 투사체 +1 · 공격력 +15% · 정원 +1
- 무장 계열 노드는 해당 무기의 **레벨**을 올린다(피해 +28%/Lv, Lv3·5에서 투사체 추가).
- 노드 효과는 모두 파생 계산이라 포인트 회수/재투자가 안전하다.

### 2) 무장 — 역할이 겹치지 않는 8종 (모함) + 4종 (아군)
| 무장 | 역할 | 메커니즘 |
|---|---|---|
| 레일건 | 단발 관통 | 고속 슬러그, 관통 3, 긴 사거리 |
| 플라즈마 포 | 연사 확산 | 3연장 볼트, 짧은 사거리 |
| 어뢰 발사관 | 유도 폭발 | 추적 + 범위 폭발 |
| 드론 베이 | 자율 드론 | 모함 주위를 도는 사출 드론 |
| 소닉 쇼크 | 근접 광역 | 사방 음파 + 넉백 |
| 기뢰 살포기 | 설치 폭발 | 지나온 자리에 기뢰 |
| 테슬라 아크 | 연쇄 전격 | 3~5기 연쇄 |
| 에딜륨 랜스 | 관통 빔 | 일직선 전체 관통 |

아군 무장은 `벡터 캐논(연사) · 플럭 산탄(확산) · 절단 빔(지속) · 수중 작살(관통 단발)` 4종으로,
모함 무장과 이름·메커니즘이 겹치지 않는다. 무기는 도크 무장고에서 에딜륨으로 설치한다.

### 3) 후반 난이도 스케일링
`threat()`가 **모함 레벨 · 함대 규모 · 투자한 숙련 노드 · 섹터 · 경과 시간**을 합산해
적 체력/공격력/이동/사격 주기/스폰 밀도/장갑/보스 체력을 함께 올린다.

- 적 체력 `1 → 최대 7.5배`, 공격력 `1 → 최대 4.2배`, 장갑 `0 → 32%` (피해 감소)
- 스폰 간격 단축(`×1 → ×2.4`), 편대 규모 증가, 정예 편대 주기 24s → 13s
- 위협도 2.1 이상이면 **추격자 편대**(모함 쪽으로 기습하는 정예) 추가
- 보스는 체력·공격력·공격 주기가 함께 상승(3섹터 최종 보스 기준 최대 4배 이상)
- 플레이어가 강해질수록 적도 같이 강해져, 포지셔닝·스킬 타이밍·함대 보충 판단이 계속 필요하다.

### 4) 그래픽 — 무료(CC0) 픽셀 에셋으로 통일
직접 그린 도트를 전부 버리고 **Foozle의 Void 시리즈(CC0)** 하나로 통일했다.
모함·아군·적·보스·투사체·폭발·소품·배경 먼지까지 같은 화풍·같은 팔레트를 쓰고,
모든 함선을 동일 픽셀 밀도(1.5배)로 그린다. `imageSmoothingEnabled=false` /
`image-rendering:pixelated` 유지.

- 모함: Nairan Battlecruiser(토나티우) / Nairan Dreadnought 색조변형(프라펫)
- 아군: Nairan Scout·Frigate·Torpedo Ship·Support Ship
- 적: Kla'ed 함대(1·2섹터) · Nautolan 함대(3섹터)
- 보스: Kla'ed Battlecruiser · Dreadnought / Nautolan Dreadnought
- 이펙트: 함선 파괴 시트(9~10프레임), 원형 실드(12프레임), 소행성 폭발, 열수 분출 화염
- 소품: 소행성 6종 회전/색조 변형, 거대 암초, 잔해, 배경 성진(星塵) 레이어

에셋 출처(모두 **CC0 1.0**):

| 팩 | 저작 | 링크 |
|---|---|---|
| Void - Main Ship | Foozle (커미션: David) | https://foozlecc.itch.io/void-main-ship |
| Void - Fleet Pack 1 Kla'ed | Foozle | https://foozlecc.itch.io/void-fleet-pack-1 |
| Void - Fleet Pack 2 Nairan | Foozle | https://foozlecc.itch.io/void-fleet-pack-2 |
| Void - Fleet Pack 3 Nautolan | Foozle | https://foozlecc.itch.io/void-fleet-pack-3 |
| Void - Environment Pack | Foozle | https://foozlecc.itch.io/void-environment-pack |
| Void - Pickups Pack | Foozle | https://foozlecc.itch.io/void-pickups-pack |

라이선스 전문: https://creativecommons.org/publicdomain/zero/1.0/ · 재빌드 절차는 [`assets/README.md`](assets/README.md).

## 파일 구조
```
panthalassa/
  index.html          게임 본체 (스프라이트 메타데이터 인라인)
  assets/             CC0 픽셀 에셋 PNG + sprites.json
  assets/build_assets.py   원본 팩 → 게임 스프라이트 변환 스크립트
  assets/README.md    라이선스·출처·빌드 절차
```
