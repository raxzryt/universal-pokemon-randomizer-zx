# PokeRando KR 개발 및 검증 현황

이 저장소는 Universal Pokemon Randomizer ZX v4.6.1을 기반으로 합니다. 원본 저장소와 분리된 개인 포크이며 GPL-3.0 라이선스와 원본 저작권 고지를 유지합니다.

## 현재 반영된 변경

### 한국판 플래티넘 진화 규칙
- ROM 코드가 `CPUK`이고 ROM 유형이 Platinum일 때만 실행됩니다.
- 기존 진화 대상 종을 바꾸지 않습니다.
- 한 가지 진화 경로만 가진 포켓몬의 진화 조건을 레벨 1로 변경합니다.
- 분기 진화, Nincada, `LEVEL_CREATE_EXTRA`, `LEVEL_IS_EXTRA`는 안전을 위해 건드리지 않습니다. 4세대의 분기 진화 처리 및 껍질몬 생성은 별도 검증이 필요합니다.
- 진화 데이터 기록 직전에 적용되므로 다른 세대/게임에는 적용되지 않습니다.

### 한국어 UI
- `Bundle_ko.properties`를 추가했습니다.
- Windows/macOS/Linux 실행 스크립트가 JVM 한국어 로케일(`ko_KR`)로 실행되도록 수정했습니다.
- 현재 기본 UI 문자열 중 일부를 한국어로 번역했습니다. 번역하지 않은 키는 ResourceBundle 규칙에 따라 기본 영어 `Bundle.properties`로 대체됩니다. 따라서 현재 상태를 완전 한글화라고 부르지는 않습니다.

## 로컬 검증

프로젝트 원본은 IntelliJ IDEA에서 여는 방식으로 빌드합니다. 공식 빌드 안내:
https://github.com/Ajarmar/universal-pokemon-randomizer-zx/wiki/Building-Universal-Pokemon-Randomizer-ZX

1. JDK 8 이상 64비트를 설치합니다.
2. 저장소를 IntelliJ IDEA에서 엽니다.
3. 메인 클래스를 `com.dabomstew.pkrandom.newgui.NewRandomizerGUI`, 프로그램 인수를 `please-use-the-launcher`로 지정합니다.
4. 한국어 로케일 옵션 `-Duser.language=ko -Duser.country=KR`을 VM 옵션에 추가합니다.
5. 컴파일 후 한국판 플래티넘 ROM으로 ROM 인식, 랜덤화 저장, 진화 데이터, 로그 파일을 확인합니다.

## 자동화된 리소스 검사

Python 3만 있으면 아래 명령으로 번역 파일 키와 실행 스크립트 옵션을 검사할 수 있습니다.

```bash
python util/verify_korean_bundle.py
```

이 검사는 번역 리소스의 키 일치와 로케일 설정을 확인합니다. Java 컴파일, 실제 ROM 생성, 게임 내 진화 동작을 대신 검증하지는 않습니다.

## 남은 작업 / 미검증 항목
- 전체 659개 GUI 리소스 키의 번역 및 툴팁/오류 메시지 현지화
- 분기 진화를 모두 레벨 1로 만드는 게임 코드 수정 가능성 조사
- 종족값/타입/특성/진화/기술/트레이너/야생/아이템의 한국어 상세 로그 형식 검증
- Java 컴파일 및 실제 ROM 출력 테스트
- 실제 게임에서 진화와 저장된 ROM의 무결성 확인

ROM 테스트 전에는 원본 ROM의 백업을 보관하고, 생성된 ROM은 에뮬레이터에서 먼저 확인하세요.
