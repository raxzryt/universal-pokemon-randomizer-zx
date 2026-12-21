#!/usr/bin/env python3
"""Validate the Korean ResourceBundle overlay without third-party packages."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
GUI = ROOT / "src/com/dabomstew/pkrandom/newgui"
BASE = GUI / "Bundle.properties"
KO = GUI / "Bundle_ko.properties"
LAUNCHERS = [
    ROOT / "launcher/launcher_WINDOWS.bat",
    ROOT / "launcher/launcher_MAC.command",
    ROOT / "launcher/launcher_UNIX.sh",
]

def read_properties(path):
    values = {}
    duplicates = []
    for number, raw in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith(("#", "!")):
            continue
        match = re.match(r"([^:=\s]+)\s*[:=]\s*(.*)$", line)
        if not match:
            raise ValueError(f"{path}:{number}: 잘못된 속성 행")
        key, value = match.groups()
        if key in values:
            duplicates.append(key)
        values[key] = value
    if duplicates:
        raise ValueError(f"{path}: 중복 키: {', '.join(duplicates)}")
    return values

def main():
    base = read_properties(BASE)
    ko = read_properties(KO)
    unknown = sorted(set(ko) - set(base))
    if unknown:
        raise ValueError("기본 번들에 없는 키: " + ", ".join(unknown))
    missing_hangul = [key for key, value in ko.items() if value and not re.search(r"[가-힣]", value)]
    if missing_hangul:
        raise ValueError("한글 번역이 없는 값: " + ", ".join(missing_hangul))
    for launcher in LAUNCHERS:
        content = launcher.read_text(encoding="utf-8")
        if "-Duser.language=ko" not in content or "-Duser.country=KR" not in content:
            raise ValueError(f"{launcher}: 한국어 로케일 실행 옵션 누락")
    print(f"검사 통과: 기본 리소스 {len(base)}개, 한국어 번역 {len(ko)}개")
    print(f"미번역 항목 {len(base) - len(ko)}개는 기본 영어 리소스로 대체됩니다.")
    print("모든 실행 스크립트에 한국어 로케일 옵션이 적용되어 있습니다.")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"검사 실패: {exc}", file=sys.stderr)
        sys.exit(1)
