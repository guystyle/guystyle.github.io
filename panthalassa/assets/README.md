# 판타랏사 픽셀 에셋 (CC0)

모든 함선·투사체·폭발·소품 이미지는 무료(**CC0** = 퍼블릭 도메인) 팩에서 잘라 쓰거나,
그 팩을 게임 팔레트로 다시 칠해 씁니다. 직접 그린 도트는 사용하지 않습니다.

- 적·보스·투사체·폭발·배경 소품 → **Foozle Void** 시리즈
- 토나티우(지구) 모함·아군 → **Kenney Space Shooter Redux** 강철 함선을 냉색 팔레트로 재도색
- 프라펫(아틀란티스) 모함·아군 → **pzUH Alien Spaceship** 생체 함선을 보라/민트로 재도색

## 원본 팩

| 팩 | 제작 | 라이선스 | 다운로드 |
|---|---|---|---|
| Void - Main Ship | Foozle | CC0 1.0 | https://foozlecc.itch.io/void-main-ship |
| Void - Fleet Pack 1 (Kla'ed) | Foozle | CC0 1.0 | https://foozlecc.itch.io/void-fleet-pack-1 |
| Void - Fleet Pack 2 (Nairan) | Foozle | CC0 1.0 | https://foozlecc.itch.io/void-fleet-pack-2 |
| Void - Fleet Pack 3 (Nautolan) | Foozle | CC0 1.0 | https://foozlecc.itch.io/void-fleet-pack-3 |
| Void - Environment Pack | Foozle | CC0 1.0 | https://foozlecc.itch.io/void-environment-pack |
| Void - Pickups Pack | Foozle | CC0 1.0 | https://foozlecc.itch.io/void-pickups-pack |
| Space Shooter Redux (토나티우 기계 함선) | Kenney | CC0 1.0 | https://kenney.nl/assets/space-shooter-redux |
| Alien Spaceship Sprite Pack (프라펫 유기체 함선) | pzUH | CC0 1.0 | https://opengameart.org/content/alien-spaceship-sprite-pack |

CC0 1.0 전문: https://creativecommons.org/publicdomain/zero/1.0/
(저작자 표기는 의무가 아니지만, 원작자에게 예의를 표해 아래에 남깁니다.)

- 배포: Foozle (www.foozle.io)
- Void 메인 함선/함대 원화 커미션: David (https://x.com/chroma_dave)
- Void 환경/픽업: Foozle

## 변환 규칙 (build_assets.py)

1. 각 함선 PNG를 앞(+x) 방향으로 90° 회전, 투명 여백 트림, 중심 피벗 유지 → `sprites.json`
2. 애니메이션(폭발/실드/화염)은 프레임 공통 크롭 박스로 잘라 흔들림 제거
3. 투사체는 프레임 중 알파 픽셀이 가장 많은 프레임을 +x 방향으로 회전해 사용
4. 프라펫 모함·아군 드론은 원본 팩의 색조만 바꿔(팔레트 시프트) 진영 구분
5. 게임은 모든 함선을 같은 픽셀 밀도(1.5배)로 그려 도트 크기를 통일

## 세력 함선 재도색 (build_factions.py)

`SpaceShooterRedux.zip`(Kenney)과 `alien_ship.zip`(pzUH)을 원본 그대로 받아 두고:

```bash
python3 build_factions.py --src /path/to/zips --out .
```

- 밝기 분포를 늘려(greeble 보존) 회색 램프로 매핑 → 기계는 냉색 강철, 유기체는 보라 갑각
- 채도가 높은 부분은 발광 액센트(청록/민트)로 승격
- 24~28색으로 양자화해 도트 밀도를 Foozle 팩과 맞춤
- Kenney 함선은 날개 폭을 0.72배로 눌러 잠수함처럼 길쭉한 실루엣으로 만든다
- 프라펫 함선은 1px 진보라 외곽선을 둘러 생체 윤곽을 강조

## 폭발 시트 (fix_boom.py)

Foozle 파괴 시트는 **선체가 멀쩡한 프레임에서 시작**한다(전투기 2프레임, 순양함 10프레임).
0번 프레임부터 잘라 쓰면 적이 터질 때마다 다른 함선 그림이 스치듯 나타난다.

```bash
python3 fix_boom.py --src /path/to/void-zips --out .
```

- 전투기 파괴 시트 9프레임 중 2~8번(파편만) 7프레임만 `boom0..6`으로 저장
- 대형 폭발은 순양함 시트를 쓰지 않고 같은 파편 프레임을 크게 그린다(모든 보스 공용)

## 재빌드

원본 zip을 모두 받아 한 폴더에 두고:

```bash
python3 build_assets.py --src /path/to/void-zips --out .
python3 build_factions.py --src /path/to/zips --out .
python3 fix_boom.py --src /path/to/void-zips --out .
```

`sprites.json`이 갱신되면 `index.html`의 `SPRITE_META` 상수를 같은 내용으로 맞춘다
(스크립트가 `sprite_meta.js`도 함께 출력한다).
