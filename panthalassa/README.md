# 판타랏사 · 심연 함대 (Panthalassa: Abyssal Fleet)

뱀서라이크(Vampire Survivors) + FTL 스타일로 다시 만든 심해 SF 액션 로그라이트.
단일 HTML 파일(`index.html`)로 동작하며 외부 요청·외부 라이브러리가 없습니다. 모바일 사파리/크롬 터치 지원.

- 플레이: https://guystyle.github.io/panthalassa/
- 원본: `index.html` (자체 완결형, 스프라이트는 Base64 Data URI로 임베드)

## 게임 구성

- **진영/모함**: 지구인 `토나티우`(강철·레일건) / 아틀란티스 `프라펫`(생체·플라즈마·드론)
- **전투**: 사방에서 몰려오는 적 웨이브, 자동 발사 무기, 에딜륨 코어 젬 회수 → 레벨업 3지선다 카드
- **FTL 도크**: 함선 설계도 위 하드포인트(선수·중앙 포탑·현측·선미)에 무기 배치, 리액터 전력(WEP/SHD/ENG/SEN) 배분
- **섹터**: 1 대륙붕 해구 → 2 열수 분출공 지대 → 3 고대 아틀란티스 심연 (각 섹터 보스)
- **조작**: WASD/방향키·마우스 드래그(가상 스틱), SPACE 스킬, TAB 도크, 1·2·3 카드 선택

## 크레딧 (모두 CC0)

- **Kenney** — *Space Shooter Redux* (함선·운석·이펙트 파츠), *Space Shooter Extension* (스테이션·미사일 파츠)
- **Kenney** — *UI Pack: Sci-Fi* (HUD 플레이트·버튼·크로스헤어)
- **ansimuz** — *Space Ship Shooter Pixel Art Assets* (소형 적기·폭발 프레임)
- **Spring Spring** — *Seafloor Tiles 24x24* (해저 데칼)
- 모함·보스·이펙트·배경 프롭은 이 프로젝트를 위해 같은 팔레트 파이프라인으로 직접 제작

사운드는 WebAudio로 실시간 합성합니다(외부 오디오 파일 없음).
