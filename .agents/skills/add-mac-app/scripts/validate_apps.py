#!/usr/bin/env python3
"""
data/apps.json의 문법, 필수 필드, 중복 ID, URL 형식, Homebrew Cask 형식,
날짜 형식 등을 자동으로 검사하는 무결성 검증 스크립트입니다.
"""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

# 허용되는 값들의 집합(Set) 정의
VALID_CATEGORIES = {"productivity", "media", "menubar", "dev"}
VALID_COLORS = {"blue", "purple", "amber", "emerald", "rose", "cyan", "indigo"}
VALID_ICONS = {
    "wrench", "image", "folder", "mic", "play",
    "tray", "bolt", "terminal", "sparkles", "default"
}
VALID_STATUSES = {"사용 중", "관심", "추천", ""}

# 반드시 존재하고 비어 있으면 안 되는 핵심 필드 목록
REQUIRED_FIELDS = [
    "id", "name", "krName", "category", "color",
    "badge", "pricing", "tagline", "features", "links"
]


def is_valid_url(url: str) -> bool:
    """URL이 http:// 또는 https://로 시작하고 공백이 없는지 검사합니다."""
    return isinstance(url, str) and url.startswith(("http://", "https://")) and " " not in url


def validate(file_path: Path) -> list[str]:
    """JSON 파일을 읽어 모든 규칙을 검사하고, 발견된 오류 메시지 목록을 반환합니다."""
    errors: list[str] = []

    # 1. 파일 존재 여부 확인
    if not file_path.exists():
        return [f"파일을 찾을 수 없습니다: {file_path}"]

    # 2. JSON 문법 파싱 검사 (쉼표 누락, 따옴표 오류 등 탐지)
    try:
        data = json.loads(file_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [f"JSON 문법 오류 (줄 {e.lineno}, 칸 {e.colno}): {e.msg}"]

    # 3. 최상위 구조가 배열(list)인지 확인
    if not isinstance(data, list):
        return ["최상위 구조는 앱 객체들의 배열(list)이어야 합니다."]

    seen_ids: set[str] = set()

    # 4. 각 앱 항목을 순회하며 세부 규칙 검증
    for idx, app in enumerate(data, start=1):
        if not isinstance(app, dict):
            errors.append(f"[{idx}번째 항목] 각 항목은 JSON 객체(dict)여야 합니다.")
            continue

        prefix = f"[{idx}번째 항목 ({app.get('id', 'unknown')})]"

        # 4-1. 필수 필드 누락 및 빈 값 검사
        for field in REQUIRED_FIELDS:
            if field not in app or app[field] in ("", None, []):
                errors.append(f"{prefix} 필수 필드 누락 또는 비어 있음: {field}")

        # 4-2. setupTip 또는 setupSteps 중 최소 하나는 존재해야 함
        has_tip = isinstance(app.get("setupTip"), str) and app["setupTip"].strip() != ""
        has_steps = isinstance(app.get("setupSteps"), list) and len(app["setupSteps"]) > 0
        if not has_tip and not has_steps:
            errors.append(f"{prefix} setupTip 또는 setupSteps 중 최소 하나는 입력해야 합니다.")

        if "setupSteps" in app and app["setupSteps"] is not None:
            if not isinstance(app["setupSteps"], list) or not all(
                isinstance(s, str) and s.strip() for s in app["setupSteps"]
            ):
                errors.append(f"{prefix} setupSteps는 비어 있지 않은 문자열 배열이어야 합니다.")

        # 4-3. ID 형식 및 중복 검사
        app_id = app.get("id", "")
        if not re.match(r"^[a-z0-9-]+$", str(app_id)):
            errors.append(f"{prefix} id는 영문 소문자/숫자/하이픈만 허용: {app_id}")
        if app_id in seen_ids:
            errors.append(f"{prefix} 중복된 id 발견: {app_id}")
        seen_ids.add(app_id)

        # 4-4. 카테고리, 색상, 아이콘, 개인 상태 허용값 검사
        if app.get("category") not in VALID_CATEGORIES:
            errors.append(f"{prefix} 허용되지 않은 category: {app.get('category')}")
        if app.get("color") not in VALID_COLORS:
            errors.append(f"{prefix} 허용되지 않은 color: {app.get('color')}")
        if "icon" in app and app["icon"] not in VALID_ICONS:
            errors.append(f"{prefix} 허용되지 않은 icon: {app.get('icon')}")
        if "myStatus" in app and app["myStatus"] not in VALID_STATUSES:
            errors.append(f"{prefix} 허용되지 않은 myStatus: {app.get('myStatus')}")

        # 4-5. 불리언(true/false) 필드 타입 검사
        for bool_field in ("isOpenSource", "isFree", "featured"):
            if bool_field in app and not isinstance(app[bool_field], bool):
                errors.append(f"{prefix} {bool_field}는 true 또는 false여야 합니다.")

        # 4-6. features 내부 구조 검사 (각 기능에 title, desc 필수)
        features = app.get("features")
        if isinstance(features, list):
            for f_idx, feat in enumerate(features, start=1):
                if not isinstance(feat, dict):
                    errors.append(f"{prefix} features[{f_idx}]는 객체여야 합니다.")
                    continue
                if not isinstance(feat.get("title"), str) or not feat["title"].strip():
                    errors.append(f"{prefix} features[{f_idx}].title이 비어 있습니다.")
                if not isinstance(feat.get("desc"), str) or not feat["desc"].strip():
                    errors.append(f"{prefix} features[{f_idx}].desc가 비어 있습니다.")
        else:
            errors.append(f"{prefix} features는 배열이어야 합니다.")

        # 4-7. links URL 형식 검사
        links = app.get("links")
        if isinstance(links, dict):
            primary_url = links.get("primaryUrl", "")
            if not is_valid_url(primary_url):
                errors.append(f"{prefix} primaryUrl은 공백 없는 http(s):// 형식이어야 함: {primary_url}")
            if not isinstance(links.get("primaryLabel"), str) or not links["primaryLabel"].strip():
                errors.append(f"{prefix} links.primaryLabel이 비어 있습니다.")

            secondary_url = links.get("secondaryUrl", "")
            if secondary_url and not is_valid_url(secondary_url):
                errors.append(f"{prefix} secondaryUrl은 공백 없는 http(s):// 형식이어야 함: {secondary_url}")
        else:
            errors.append(f"{prefix} links는 객체여야 합니다.")

        # 4-8. sourceUrl 형식 검사 (입력된 경우만)
        source_url = app.get("sourceUrl", "")
        if source_url and not is_valid_url(source_url):
            errors.append(f"{prefix} sourceUrl은 공백 없는 http(s):// 형식이어야 함: {source_url}")

        # 4-9. brewCask 형식 검사 (null 또는 공백 없는 cask 이름/tap 경로만 허용)
        brew_cask = app.get("brewCask")
        if brew_cask is not None:
            if not isinstance(brew_cask, str) or not brew_cask.strip():
                errors.append(f"{prefix} brewCask는 null이거나 비어 있지 않은 문자열이어야 합니다.")
            elif " " in brew_cask or "brew " in brew_cask:
                errors.append(
                    f"{prefix} brewCask에는 'brew install --cask' 없이 순수 cask 이름만 입력하세요: {brew_cask}"
                )

        # 4-10. tags 배열 검사
        if "tags" in app and app["tags"] is not None:
            if not isinstance(app["tags"], list) or not all(
                isinstance(t, str) and t.strip() for t in app["tags"]
            ):
                errors.append(f"{prefix} tags는 비어 있지 않은 문자열 배열이어야 합니다.")

        # 4-11. addedAt 날짜 형식(YYYY-MM-DD) 검사
        added_at = app.get("addedAt")
        if added_at:
            try:
                datetime.strptime(str(added_at), "%Y-%m-%d")
            except ValueError:
                errors.append(f"{prefix} addedAt은 YYYY-MM-DD 형식이어야 합니다: {added_at}")

    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description="Mac Apps JSON DB 유효성 검증기")
    parser.add_argument("json_path", type=Path, help="검증할 apps.json 파일 경로")
    args = parser.parse_args()

    errors = validate(args.json_path)
    if errors:
        print("❌ 검증 실패:")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)

    count = len(json.loads(args.json_path.read_text(encoding="utf-8")))
    print(f"✅ 검증 통과! 총 {count}개의 맥 앱 데이터가 정상입니다.")


if __name__ == "__main__":
    main()
