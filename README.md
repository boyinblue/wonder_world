# 🕹️ Wonder World Arcade Hub

사방에서 몰려오는 벌레를 처치하는 **Crazy Bugs**와 횡스크롤 액션 플랫폼 **Wonder World** 두 가지 게임이 포함된 브라우저 게임 모음입니다.

---

## 🚀 실행 방법

### 방법 1 — 파일 직접 열기 (가장 간단)

1. 이 저장소를 클론하거나 ZIP으로 다운로드합니다.
   ```bash
   git clone https://github.com/boyinblue/wonder_world.git
   ```
2. 폴더 안의 `index.html` 파일을 **크롬 / 엣지 / 파이어폭스** 등 최신 브라우저로 엽니다.
   - Windows: 파일 탐색기에서 `index.html` 더블클릭
   - Mac/Linux: `open index.html` 또는 파일 탐색기에서 더블클릭
3. **Arcade Hub** 화면이 나타나면 원하는 게임의 **플레이** 버튼을 클릭합니다.

### 방법 2 — VS Code Live Server (권장)

1. VS Code에서 폴더를 열고 **Live Server** 확장을 설치합니다.
2. `index.html`에서 우클릭 → **Open with Live Server** 선택.
3. 브라우저에서 자동으로 허브 페이지가 열립니다.

---

## 🎮 게임 소개

### Crazy Bugs
중앙에서 사방으로 몰려오는 벌레 떼를 마우스로 조준·사격해 최대한 오래 버티는 게임입니다.

| 조작 | 설명 |
|------|------|
| 방향키 | 플레이어 이동 |
| 마우스 이동 | 조준 |
| 마우스 왼쪽 버튼 (홀드) | 발사 |
| `1` | 🔪 나이프 (근접) |
| `2` | 🔫 권총 (단발, 무한) |
| `3` | 🔫 산탄총 (3발 포물선, 픽업 필요) |
| `4` | 🚀 유도탄 (적 자동 추적, 픽업 필요) |
| `5` | ⚡ 연발총 (홀드 연사, 픽업 필요) |

**핵 단축키**

| 키 | 기능 |
|----|------|
| `G` | ★ GOD — 무적 모드 토글 |
| `A` | ∞ AMMO — 무한 탄약 토글 |
| `N` | 💥 NUKE — 화면의 모든 벌레 즉시 폭파 |
| `V` | ⚡ SPEED — 이동속도 2.5배 토글 |

---

### Wonder World
좌우 이동 기반 횡스크롤 액션 플랫폼 게임입니다. 적을 피하거나 처치하며 최대한 멀리 이동해 점수를 올리세요.

| 조작 | 설명 |
|------|------|
| `←` `→` | 이동 |
| `↑` | 점프 |
| `↓` | 앉기 |
| `Space` | 발사 / 나이프 (탄약 없을 때) |
| `1` | 🔪 나이프 (근접) |
| `2` | 🔫 권총 (단발, 무한) |
| `3` | 🔫 산탄총 (픽업 필요) |
| `4` | 🚀 유도탄 (픽업 필요) |
| `5` | ⚡ 연발총 (Space 홀드, 픽업 필요) |

**핵 단축키**

| 키 | 기능 |
|----|------|
| `G` | ★ GOD — 무적 모드 토글 |
| `F` | ∞ AMMO — 무한 탄약 토글 |
| `N` | 💥 NUKE — 화면의 모든 적 즉시 제거 |
| `V` | ⚡ SPEED — 이동속도 2.5배 토글 |

---

## 📁 파일 구조

```
wonder_world/
├── index.html              # Arcade Hub (게임 선택 허브)
├── <게임이름>/              # 게임마다 폴더 하나
│   ├── index.html          #   게임 본체
│   └── thumb.svg           #   허브 카드 썸네일
├── block_world/help.html   # 블록 월드 도움말
├── noun_word_chain/
│   ├── AllNouns.js         #   끝말잇기 명사 사전 (scripts/build_nouns.py로 생성)
│   └── data/               #   표준국어대사전 원본 (배포 제외)
├── spot_the_difference/photos/  # 예시 사진 (배포 제외)
├── chess/                  # 파이썬 데스크톱 체스 (옛 boyinblue/chess 저장소, 이력 포함)
├── blokus/                 # 파이썬 블로커스 (옛 boyinblue/blokus 저장소, 이력 포함)
├── scripts/                # 썸네일 생성, 사전 생성, 배포, 동기화 스크립트
└── README.md               # 이 파일
```

새 게임은 `<게임이름>/index.html`로 만들고, 허브로 돌아가는 링크는 `../index.html`을 씁니다.

---

## 📚 자료 출처

- `noun_word_chain/AllNouns.js`와 `noun_word_chain/data/`는 국립국어원 「표준국어대사전」(stdict.korean.go.kr)
  내려받기 자료를 가공한 것입니다. 이 자료는 CC BY-SA 2.0 KR(저작자 표시·동일조건변경허락) 조건으로 알려져 있으니,
  다시 배포할 때는 출처를 밝히고 같은 조건을 따르세요.
- 체스 기물·배경·아이콘(`chess/img/`)은 `chess/img/make_pieces.py`로 새로 그린 것입니다.
- 게임 썸네일(`*/thumb.svg`)은 `scripts/make_thumbs.py`로 그린 것입니다.

---

## 🛠️ 요구사항

- 최신 브라우저 (Chrome 90+, Edge 90+, Firefox 90+ 이상)
- 별도 설치 불필요 — 순수 HTML/CSS/JavaScript로 작성됨
