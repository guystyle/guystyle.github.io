# 판타랏사 픽셀 에셋 (CC0)

모든 함선·투사체·폭발·소품 이미지는 **Foozle**의 무료(CC0=퍼블릭 도메인) 픽셀아트 팩에서 잘라 씁니다.
직접 그린 도트는 사용하지 않습니다.

## 원본 팩

| 팩 | 제작 | 라이선스 | 다운로드 |
|---|---|---|---|
| Void - Main Ship | Foozle | CC0 1.0 | https://foozlecc.itch.io/void-main-ship |
| Void - Fleet Pack 1 (Kla'ed) | Foozle | CC0 1.0 | https://foozlecc.itch.io/void-fleet-pack-1 |
| Void - Fleet Pack 2 (Nairan) | Foozle | CC0 1.0 | https://foozlecc.itch.io/void-fleet-pack-2 |
| Void - Fleet Pack 3 (Nautolan) | Foozle | CC0 1.0 | https://foozlecc.itch.io/void-fleet-pack-3 |
| Void - Environment Pack | Foozle | CC0 1.0 | https://foozlecc.itch.io/void-environment-pack |
| Void - Pickups Pack | Foozle | CC0 1.0 | https://foozlecc.itch.io/void-pickups-pack |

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

## 재빌드

원본 zip을 모두 받아 한 폴더에 두고:

```bash
python3 build_assets.py --src /path/to/void-zips --out .
```

`sprites.json`이 갱신되면 `index.html`의 `SPRITE_META` 상수를 같은 내용으로 맞춘다
(스크립트가 `sprite_meta.js`도 함께 출력한다).
