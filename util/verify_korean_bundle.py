#!/usr/bin/env python3
"""Static checks for PokeRando KR localization and requested default profile."""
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

def require_contains(path, content, needles):
    missing = [needle for needle in needles if needle not in content]
    if missing:
        raise ValueError(f"{path}: 필수 구현 누락: " + ", ".join(missing))

def main():
    base = load(GUI / "Bundle.properties")
    ko = load(GUI / "Bundle_ko.properties")
    unknown = sorted(set(ko) - set(base))
    if unknown:
        raise ValueError("기본 번들에 없는 키: " + ", ".join(unknown))
    missing_keys = sorted(set(base) - set(ko))
    if missing_keys:
        raise ValueError("한국어 리소스에 누락된 키: " + ", ".join(missing_keys))
    visible_count = sum(1 for k in base if k.endswith((".text", ".title")))
    non_korean = [k for k, v in ko.items() if v and v.strip() not in ("...", "…")
                  and not re.search(r"[가-힣]", decode_unicode_escapes(v))]
    if non_korean:
        raise ValueError("한글이 없는 번역: " + ", ".join(non_korean))

    for form_path in GUI.glob("*.form"):
        form_text = form_path.read_text(encoding="utf-8")
        hardcoded = [value for value in re.findall(r'<text value="([^"]*)"', form_text)
                     if re.search(r"[A-Za-z]{3,}", value)]
        if hardcoded:
            raise ValueError(f"{form_path.name}: 폼에 남은 영문 화면 문구: " + ", ".join(hardcoded))

    for rel in ("launcher/launcher_WINDOWS.bat", "launcher/launcher_MAC.command", "launcher/launcher_UNIX.sh"):
        content = (ROOT / rel).read_text(encoding="utf-8")
        require_contains(rel, content, ("-Duser.language=ko", "-Duser.country=KR", "PokeRandoZX.jar"))

    settings = (ROOT / "src/com/dabomstew/pkrandom/Settings.java").read_text(encoding="utf-8")
    require_contains("Settings.java", settings, (
        "baseStatisticsMod = BaseStatisticsMod.RANDOM",
        "abilitiesMod = AbilitiesMod.RANDOMIZE",
        "typesMod = TypesMod.UNCHANGED",
        "randomizeMovePowers = true",
        "movesetsMod = MovesetsMod.COMPLETELY_RANDOM",
        "startWithGuaranteedMoves = true",
        "guaranteedMoveCount = 4",
        "trainersMod = TrainersMod.RANDOM",
        "trainersLevelModified = true",
        "trainersLevelModifier = 50",
        "wildPokemonMod = WildPokemonMod.RANDOM",
        "useMinimumCatchRate = true",
        "minimumCatchRateLevel = 3",
        "randomizeWildPokemonHeldItems = true",
        "tmsMod = TMsMod.RANDOM",
        "fieldItemsMod = FieldItemsMod.RANDOM",
    ))

    settings_source = (ROOT / "src/com/dabomstew/pkrandom/Settings.java").read_text(encoding="utf-8")
    require_contains("Settings.java", settings_source, (
        "public void enforceKoreanPlatinumProfile()",
        "setTypesMod(TypesMod.UNCHANGED)",
        "setEvolutionsMod(EvolutionsMod.UNCHANGED)",
        "setRandomizeMovePowers(true)",
        "setRandomizeMoveAccuracies(false)",
        "setRandomizeMovePPs(false)",
        "setRandomizeMoveTypes(false)",
        "setRandomizeMoveCategory(false)",
        "setUpdateMoves(false)",
    ))

    batch_settings = (ROOT / "src/com/dabomstew/pkrandom/BatchRandomizationSettings.java").read_text(encoding="utf-8")
    require_contains("BatchRandomizationSettings.java", batch_settings, ("generateLogFile = true;",))

    gui = (ROOT / "src/com/dabomstew/pkrandom/newgui/NewRandomizerGUI.java").read_text(encoding="utf-8")
    require_contains("NewRandomizerGUI.java", gui, (
        "defaultSettings.tweakForRom(romHandler)",
        "restoreStateFromSettings(defaultSettings)",
        "enforceKoreanPlatinumLocks()",
        "ptRandomCompletelyRadioButton.setEnabled(false)",
        "peRandomRadioButton.setEnabled(false)",
        "mdRandomizeMovePowerCheckBox.setSelected(true)",
        "mdRandomizeMoveTypesCheckBox.setEnabled(false)",
        "mdUpdateMovesCheckBox.setEnabled(false)",
        "mdUpdateComboBox.setEnabled(false)",
        "always save the detailed log",
        "saveLogFile(filename, out)",
    ))

    offsets = (ROOT / "src/com/dabomstew/pkrandom/config/gen4_offsets.ini").read_text(encoding="utf-8")
    require_contains("gen4_offsets.ini", offsets, (
        "[Platinum (K)]",
        "Game=CPUK",
        "Type=Plat",
        "CopyFrom=Platinum (U)",
    ))

    gen4 = (ROOT / "src/com/dabomstew/pkrandom/romhandlers/Gen4RomHandler.java").read_text(encoding="utf-8")
    require_contains("Gen4RomHandler.java", gen4, (
        "applyKoreanPlatinumLevelOneEvolutions",
        "Gen4Constants.Type_Plat",
        '"CPUK".equalsIgnoreCase(romEntry.romCode)',
        "KoreanPlatinumEvolutionRules.apply(pokes)",
    ))
    evolution_rules = (ROOT / "src/com/dabomstew/pkrandom/romhandlers/KoreanPlatinumEvolutionRules.java").read_text(encoding="utf-8")
    require_contains("KoreanPlatinumEvolutionRules.java", evolution_rules, (
        "evolution.extraInfo = 1",
        "evolution.type.usesLevel()",
        "pokemon.evolutionsFrom.size() == 1",
        "pokemon.number == Species.nincada",
    ))

    for rel, forbidden in (
        ("src/com/dabomstew/pkrandom/newgui/CustomNamesEditorDialog.java", (
            "Welcome to the custom names editor",
            "Randomize Trainer Names",
            "unsaved changes to your custom names",
        )),
        ("src/com/dabomstew/pkrandom/newgui/NewRandomizerGUI.java", (
            "Would you like to output your 3DS game",
            "Current Settings String:",
            "Load Settings String:",
            "Get/Load Settings String",
            "Misc. Tweaks",
        )),
    ):
        source = (ROOT / rel).read_text(encoding="utf-8")
        remaining = [phrase for phrase in forbidden if phrase in source]
        if remaining:
            raise ValueError(f"{rel}: 남은 영문 UI 문구: " + ", ".join(remaining))

    randomizer = (ROOT / "src/com/dabomstew/pkrandom/Randomizer.java").read_text(encoding="utf-8")
    require_contains("Randomizer.java", randomizer, (
        "private boolean isKoreanPlatinumProfile()",
        "settings.enforceKoreanPlatinumProfile()",
        "!preserveKoreanPlatinumEvolutionGraph && settings.getTypesMod()",
        "settings.setRandomizeMovePowers(true)",
        "settings.setRandomizeMoveAccuracies(false)",
        "settings.setRandomizeMovePPs(false)",
        "settings.setRandomizeMoveTypes(false)",
        "settings.setRandomizeMoveCategory(false)",
        "settings.setUpdateMoves(false)",
        "settings.setUpdateMovesLegacy(false)",
        "!preserveKoreanPlatinumEvolutionGraph && settings.getEvolutionsMod()",
        "settings.isLimitPokemon() && !preserveKoreanPlatinumEvolutionGraph",
        "settings.isChangeImpossibleEvolutions() && !preserveKoreanPlatinumEvolutionGraph",
        "settings.isMakeEvolutionsEasier() && !preserveKoreanPlatinumEvolutionGraph",
        "settings.isRemoveTimeBasedEvolutions() && !preserveKoreanPlatinumEvolutionGraph",
        "private String koreanTypeName(Type type)",
        "koreanTypeName(pkmn.primaryType)",
        "private String koreanTrainerPokemonString",
        "진화 시 습득: ",
        "교배 기술:",
        "한국판 플래티넘 전용 규칙",
        "private void logKoreanPlatinumEvolutionRules(PrintStream log)",
        "원본 타입        |체력|공격|방어|특공|특방|속도",
        "pkmn.number, pkmn.fullName(), typeString",
        "logKoreanPlatinumEvolutionRules(log)",
        "pokemonTraitsChanged || preserveKoreanPlatinumEvolutionGraph",
        "--포켓몬 종족값 및 타입--",
        "번호|이름",
        "|특성",
        "private String koreanMoveCategory(MoveCategory category)",
        "소요 시간:",
        "난수 생성 횟수:",
    ))

    print(f"통과: 기본 리소스 {len(base)}개, 한국어 리소스 키 {len(ko)}개")
    print(f"모든 화면 텍스트/제목 {visible_count}개 번역 확인")
    print("기본 랜덤화 프로필, 한국판 플래티넘 진화, 자동 로그 및 한글 로그 검사 통과")

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"검사 실패: {error}", file=sys.stderr)
        sys.exit(1)
