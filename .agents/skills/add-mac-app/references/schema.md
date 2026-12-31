# data/apps.json 데이터 스키마 명세

## 1. 허용 카테고리 (`category`)
| 값 | 표시 이름 | 용도 |
| :--- | :--- | :--- |
| `productivity` | 시스템·생산성 | 런처, 창 관리, 파일 관리, 클립보드, AI 받아쓰기 |
| `media` | 꾸미기·미디어 | 배경화면, 동영상/음악 플레이어, 화면 녹화 |
| `menubar` | 메뉴바·하드웨어 | 메뉴바 정리, 배터리/케이블/디스플레이 진단 |
| `dev` | 개발·터미널 | 터미널, 에디터, Git/Docker 유틸리티 |

## 2. 허용 테마 색상 (`color`)
`blue` | `purple` | `amber` | `emerald` | `rose` | `cyan` | `indigo`

## 3. 허용 내장 아이콘 키 (`icon`, 선택)
`wrench` | `image` | `folder` | `mic` | `play` | `tray` | `bolt` | `terminal` | `sparkles` | `default`

## 4. 허용 개인 사용 상태 (`myStatus`, 선택)
`"사용 중"` | `"관심"` | `"추천"` | `""`

## 5. 앱 객체 JSON 스키마 예시

```json
{
  "id": "raycast",
  "name": "Raycast",
  "krName": "레이캐스트",
  "category": "productivity",
  "color": "rose",
  "icon": "sparkles",
  "badge": "초고속 런처",
  "pricing": "기본 무료 (Pro 선택)",
  "isOpenSource": false,
  "isFree": true,
  "featured": false,
  "tagline": "맥 기본 Spotlight를 완벽 대체하는 확장형 생산성 런처",
  "features": [
    {
      "title": "올인원 기본 도구",
      "desc": "클립보드 히스토리, 창 분할, 스니펫, 계산기를 별도 앱 없이 기본 제공",
      "tag": "기본 내장"
    },
    {
      "title": "강력한 확장 스토어",
      "desc": "수천 개의 커뮤니티 확장 프로그램으로 Notion, GitHub, 번역 등을 즉시 실행"
    }
  ],
  "setupTip": "시스템 설정에서 기본 Spotlight 단축키를 끄고, Raycast 단축키를 Command + Space로 지정하면 가장 편합니다.",
  "setupSteps": [],
  "installNote": "",
  "links": {
    "primaryLabel": "공식 홈페이지 다운로드",
    "primaryUrl": "https://www.raycast.com/",
    "secondaryLabel": "",
    "secondaryUrl": ""
  },
  "brewCask": "raycast",
  "tags": ["런처", "스포트라이트", "클립보드", "생산성"],
  "myStatus": "추천",
  "myMemo": "",
  "sourceNote": "직접 추가",
  "sourceUrl": "",
  "timestamp": "",
  "addedAt": "2027-01-01"
}
```

## 6. 작성 체크리스트
- `id`: 영문 소문자·숫자·하이픈만 허용 (예: `folder-hub`)
- `setupTip` 또는 `setupSteps`: 둘 중 최소 하나는 반드시 채워야 함 (`setupSteps`는 Vorssaint처럼 1·2·3단계가 나뉠 때 사용)
- `brewCask`: 순수 cask 이름만 기록 (예: `"iina"` 또는 `"darrylmorley/whatcable/whatcable"`). `brew install --cask` 접두사를 넣지 말 것. Brew 미지원 시 `null`
- `featured`: 풀-와이드 강조 카드로 띄울 대표 앱만 `true`
- **보안 주의:** Public 저장소이므로 `myMemo` 등에 개인정보나 라이선스 키를 절대 넣지 말 것
