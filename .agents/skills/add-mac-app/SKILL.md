---
name: add-mac-app
description: Researches macOS apps from app names, URLs, or YouTube transcripts, verifies official download links and Homebrew Casks, adds structured entries to data/apps.json, validates the JSON, and prepares a GitHub Pages commit. Use when adding, updating, or curating macOS apps in this database. Do not use for redesigning index.html UI layout (edit index.html directly instead).
---

# 맥북 필수 앱 DB 큐레이션 & 등록 스킬

사용자가 제공한 앱 이름, 웹사이트, 또는 유튜브 영상 스크립트를 바탕으로 공식 정보를 검증해 `data/apps.json`에 등록합니다.

## 입력 유형별 분기 (Decision Tree)
- **단일 앱 이름 / URL 입력 시:** 해당 앱의 공식 정보·가격·핵심 기능·Homebrew Cask·검색용 태그를 리서치해 1개 항목을 생성한다.
- **유튜브 스크립트 / 여러 앱 목록 입력 시:** 등장하는 모든 앱을 추출하되, 스크립트에 언급된 **초기 세팅 꿀팁·추천 모델·단축키·타임스탬프**를 누락 없이 반영해 일괄 추가한다.
- **기존 앱 수정/삭제 요청 시:** `data/apps.json`에서 해당 `id` 항목만 안전하게 갱신하거나 제거한다.

## 실행 절차

### 1단계: 스키마 및 기존 DB 확인
1. 먼저 [references/schema.md](references/schema.md)를 읽어 허용된 카테고리, 색상 테마, 내장 아이콘 키, 필수/선택 JSON 필드를 확인한다.
2. `data/apps.json`을 읽어 이미 등록된 `id` 목록과 중복되지 않는지 확인한다.

### 2단계: 공식 정보 리서치 및 검증
각 앱에 대해 아래 항목을 확인한다.
1. 공식 다운로드 URL (GitHub Releases, 공식 홈페이지, 또는 Mac App Store)
2. Homebrew Cask 존재 여부 (`brew install --cask` 제외, 순수 `<이름>` 또는 `<tap>/<cask>` 문자열만 추출. 없으면 `null`)
3. 가격/라이선스 정책 (`isFree`, `isOpenSource`, `pricing`)
4. 핵심 기능(2~7개), 초보자용 초기 세팅 팁(`setupTip` 또는 `setupSteps`), 검색용 `tags`
5. 보안 점검: 공개 저장소에 노출되면 안 되는 민감정보(라이선스 키, 개인정보 등)가 없는지 확인

### 3단계: `data/apps.json` 업데이트
- `references/schema.md` 형식에 맞춰 새 앱 객체를 배열 끝에 추가한다(기존 항목의 순서와 구조는 유지).
- JSON 들여쓰기는 2칸 스페이스를 유지한다.

### 4단계: 자동 무결성 검증 (블랙박스 스크립트 실행)
- 스크립트 코드를 길게 읽지 말고 `--help`로 사용법을 확인한 뒤 실행한다:
  ```bash
  python3 .agents/skills/add-mac-app/scripts/validate_apps.py --help
  python3 .agents/skills/add-mac-app/scripts/validate_apps.py data/apps.json
  ```
- 오류가 출력되면 즉시 수정 후 통과(`✅ 검증 통과`)할 때까지 재검증한다.

### 5단계: 변경 요약 보고 및 배포 승인 요청
- 추가/수정된 앱의 이름, 카테고리, 공식 링크, Brew 명령어, 총 등록 앱 개수를 표로 요약해 사용자에게 보고한다.
- 사용자의 승인을 받은 뒤 아래 명령으로 GitHub Pages에 반영한다:
  ```bash
  git add data/apps.json
  git commit -m "feat(apps): <앱 이름> 추가"
  git push origin main
  ```
