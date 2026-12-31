# Mac Apps DB 프로젝트 규칙

## 기본 원칙
- 모든 응답, 커밋 메시지, 앱 설명, 세팅 팁, 개인 메모는 자연스러운 한국어로 작성한다.
- 앱 목록의 단일 진실 공급원(Single Source of Truth)은 `data/apps.json`이다.
- 앱을 추가·수정할 때 사용자가 명시적으로 UI 변경을 요청하지 않는 한 `index.html`은 수정하지 않는다.

## 보안 및 프라이버시 규칙 (최우선)
- 이 프로젝트는 GitHub Pages 공개(Public) 저장소 배포를 전제로 한다.
- `data/apps.json`의 `myMemo`, `setupTip`, `sourceNote` 등 모든 필드에는 **개인정보, 유료 앱 라이선스/시리얼 키, 계정 정보, 비공개 내부 URL 등 민감한 데이터를 절대 기록하지 않는다.**

## 데이터 검증 규칙
- 앱의 공식 홈페이지, 공식 GitHub Releases, Mac App Store 링크는 추측하지 말고 반드시 검색·검증된 실제 URL만 기록한다.
- Homebrew Cask 명령어(`brewCask`)는 실제 존재하는 cask 이름(또는 `tap/cask` 경로)만 기입하고, 없으면 `null`로 둔다.
- `data/apps.json`을 수정한 뒤에는 반드시 검증 스크립트(`python3 .agents/skills/add-mac-app/scripts/validate_apps.py data/apps.json`)를 실행해 오류가 없음을 확인한다.
- `git push`로 GitHub Pages에 배포하기 전에는 변경된 앱 요약을 표로 보여주고 사용자의 최종 승인을 받는다.
