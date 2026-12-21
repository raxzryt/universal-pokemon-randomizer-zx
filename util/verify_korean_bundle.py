#!/usr/bin/env python3
"""Check the Korean ResourceBundle overlay and launcher locale settings."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
GUI = ROOT / "src/com/dabomstew/pkrandom/newgui"

def load(path):
    data = {}
    for n, raw in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith(("#", "!")):
            continue
        match = re.match(r"([^:=\s]+)\s*[:=]\s*(.*)$", line)
        if not match:
            raise ValueError(f"{path}:{n}: 잘못된 속성 행")
        key, value = match.groups()
        if key in data:
            raise ValueError(f"{path}:{n}: 중복 키 {key}")
        data[key] = value
    return data

def decode_unicode_escapes(value):
    return re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), value)

def main():
    base = load(GUI / "Bundle.properties")
    ko = load(GUI / "Bundle_ko.properties")
    unknown = sorted(set(ko) - set(base))
    if unknown:
        raise ValueError("기본 번들에 없는 키: " + ", ".join(unknown))
    non_korean = [k for k, v in ko.items() if v and v.strip() not in ("...", "…") and not re.search(r"[가-힣]", decode_unicode_escapes(v))]
    if non_korean:
        raise ValueError("한글이 없는 번역: " + ", ".join(non_korean))
    for rel in ("launcher/launcher_WINDOWS.bat", "launcher/launcher_MAC.command", "launcher/launcher_UNIX.sh"):
        content = (ROOT / rel).read_text(encoding="utf-8")
        if "-Duser.language=ko" not in content or "-Duser.country=KR" not in content:
            raise ValueError(f"{rel}: 한국어 JVM 로케일 옵션 누락")
    print(f"통과: 기본 리소스 {len(base)}개, 한국어 번역 {len(ko)}개")
    print(f"미번역 {len(base)-len(ko)}개는 기본 영어 리소스로 대체됩니다.")

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"검사 실패: {error}", file=sys.stderr)
        sys.exit(1)
