# 판타랏사 픽셀아트 생성기

`panthalassa/index.html`에 들어가는 73개 스프라이트와 23개 UI 아이콘을 코드로 그리는 생성기입니다.
모든 픽셀은 1px 그리드에서 하드엣지로 찍고(안티앨리어싱 없음), 마지막에 1px 외곽선과 상단 하이라이트/하단 음영을 넣어 통일된 픽셀아트 룩을 만듭니다.

```bash
pip install pillow
python3 build.py          # -> out_sprite_meta.js, out_icons.js
```

- `pxl.py` — 픽셀 캔버스(폴리곤 스캔라인 채우기, 컬럼 프로파일, 비벨, 외곽선, PNG 내보내기)
- `ships2.py` — 팔레트/진영 정의, `ships3.py` — 모함·아군·적·보스, `ships4.py`/`ships5.py` — 함선 개선판
- `ffx.py` — 투사체·이펙트·픽업·터렛·배경 소품·UI 크롬
- `icons.py` — 레벨업/도크 픽셀 아이콘(12×12)
- `build.py` — 이름별 픽셀 배율(K)과 함께 `SPRITE_META`/`ICON_ART` JS를 출력
