# 🍎 나만의 맥북 필수 앱 DB (Mac Essentials DB)

macOS에서 유용하게 사용하는 필수 앱들을 `data/apps.json`으로 체계적으로 관리하고, GitHub Pages로 깔끔한 인포그래픽 웹페이지 형태로 볼 수 있는 개인용 데이터베이스 프로젝트입니다.

## ✨ 주요 기능
- **단일 JSON 데이터베이스 (`data/apps.json`):** 앱을 추가할 때 HTML을 수정할 필요 없이 JSON만 업데이트하면 화면이 자동으로 갱신됩니다.
- **실시간 검색 & 다중 필터:** 앱 이름(영문/한글), 기능, `#태그`, 개인 메모 검색 및 카테고리·사용 상태·오픈소스·미설치·Brew 지원 필터 지원
- **선택형 Homebrew 일괄 설치 생성기:** 원하는 앱만 골라 `brew install --cask ...` 명령어를 한 번에 생성·복사
- **설치 체크리스트 & 다크모드:** 현재 브라우저(`localStorage`)에 내 설치 진행률과 테마 자동 저장
- **Antigravity 스킬 연동 (`.agents/skills/add-mac-app/`):** `/add-mac-app` 명령 한 번으로 앱 리서치 → 공식 링크/Brew 검증 → DB 등록 → 무결성 검사 자동화

## 📁 프로젝트 구조
```text
.
├── AGENTS.md                         # Antigravity 프로젝트 규칙 (한국어, 보안, 검증)
├── README.md                         # 프로젝트 안내 문서
├── index.html                        # data/apps.json 기반 동적 인포그래픽 웹앱
├── preview.command                   # 맥북 더블클릭용 로컬 미리보기 실행기
├── data/
│   └── apps.json                     # 맥북 필수 앱 DB (단일 진실 공급원)
└── .agents/
    └── skills/
        └── add-mac-app/              # '/add-mac-app' Antigravity 워크스페이스 스킬
            ├── SKILL.md
            ├── references/schema.md
            └── scripts/validate_apps.py
```

## 🖥️ 맥북에서 로컬 미리보기 실행 방법
브라우저 보안 정책(CORS) 때문에 `index.html`을 직접 더블클릭하면 `data/apps.json`을 읽지 못합니다. 아래 두 방법 중 하나로 열어 주세요.

1. **가장 쉬운 방법:** Finder에서 `preview.command` 더블클릭 *(처음 실행 시 보안 경고가 뜨면 우클릭 → 열기)*
2. **터미널 실행:**
   ```bash
   python3 -m http.server 8080 --bind 127.0.0.1
   ```
   실행 후 브라우저에서 `http://localhost:8080` 접속

## 🤖 Antigravity로 새 앱 추가하기
Antigravity 대화창에서 아래와 같이 입력하면 공식 링크와 Homebrew Cask를 확인해 자동으로 등록하고 검증해 줍니다.

- **단일 앱 추가:** `/add-mac-app Raycast 추가해 줘`
- **유튜브 스크립트 일괄 추가:** `/add-mac-app 아래 영상 스크립트에 나온 앱 중 DB에 없는 것만 정리해서 추가해 줘`

직접 검증 스크립트를 돌릴 때:
```bash
python3 .agents/skills/add-mac-app/scripts/validate_apps.py data/apps.json
```

## ⚠️ 보안 주의사항
GitHub Pages 무료 플랜은 **공개(Public) 저장소**를 사용합니다. `data/apps.json`의 `myMemo`나 설명란에는 **개인정보, 유료 앱 라이선스/시리얼 키, 계정 정보 등 민감한 데이터를 절대 기록하지 마세요.**
