import com.dabomstew.pkrandom.pokemon.Evolution;
import com.dabomstew.pkrandom.pokemon.EvolutionType;
import com.dabomstew.pkrandom.pokemon.Pokemon;
import com.dabomstew.pkrandom.constants.Species;
import com.dabomstew.pkrandom.romhandlers.KoreanPlatinumEvolutionRules;

public final class LevelOneEvolutionRulesSmokeTest {
    private static void check(boolean condition, String message) {
        if (!condition) throw new AssertionError(message);
    }

    private static Evolution evo(Pokemon from, Pokemon to, EvolutionType type, int extra) {
        Evolution evolution = new Evolution(from, to, true, type, extra);
        from.evolutionsFrom.add(evolution);
        return evolution;
    }

    public static void main(String[] args) {
        Pokemon single = new Pokemon();
        single.number = 1;
        Pokemon singleTarget = new Pokemon();
        singleTarget.number = 2;
        Evolution singleStone = evo(single, singleTarget, EvolutionType.STONE, 84);

        Pokemon split = new Pokemon();
        split.number = 3;
        Pokemon splitA = new Pokemon();
        splitA.number = 4;
        Pokemon splitB = new Pokemon();
        splitB.number = 5;
        Evolution attackBranch = evo(split, splitA, EvolutionType.LEVEL_ATTACK_HIGHER, 20);
        Evolution defenseBranch = evo(split, splitB, EvolutionType.LEVEL_DEFENSE_HIGHER, 20);

        Pokemon mixed = new Pokemon();
        mixed.number = 6;
        Pokemon mixedA = new Pokemon();
        mixedA.number = 7;
        Pokemon mixedB = new Pokemon();
        mixedB.number = 8;
        Evolution itemDayBranch = evo(mixed, mixedA, EvolutionType.LEVEL_ITEM_DAY, 123);
        Evolution stoneBranch = evo(mixed, mixedB, EvolutionType.STONE, 84);

        Pokemon nincada = new Pokemon();
        nincada.number = Species.nincada;
        Pokemon ninjask = new Pokemon();
        ninjask.number = 291;
        Pokemon shedinja = new Pokemon();
        shedinja.number = 292;
        Evolution nincadaMain = evo(nincada, ninjask, EvolutionType.LEVEL, 20);
        Evolution nincadaExtra = evo(nincada, shedinja, EvolutionType.LEVEL_IS_EXTRA, 0);

        Pokemon extra = new Pokemon();
        extra.number = 9;
        Pokemon extraTarget = new Pokemon();
        extraTarget.number = 10;
        Evolution extraEvolution = evo(extra, extraTarget, EvolutionType.LEVEL_CREATE_EXTRA, 20);

        KoreanPlatinumEvolutionRules.apply(new Pokemon[] {single, split, mixed, nincada, extra});

        check(singleStone.type == EvolutionType.LEVEL && singleStone.extraInfo == 1,
                "single-path item evolution was not converted to level 1");
        check(singleStone.to == singleTarget, "single-path target species changed");
        check(attackBranch.type == EvolutionType.LEVEL_ATTACK_HIGHER && attackBranch.extraInfo == 1,
                "attack split selector or level threshold changed incorrectly");
        check(defenseBranch.type == EvolutionType.LEVEL_DEFENSE_HIGHER && defenseBranch.extraInfo == 1,
                "defense split selector or level threshold changed incorrectly");
        check(attackBranch.to == splitA && defenseBranch.to == splitB,
                "split evolution target species changed");
        check(itemDayBranch.type == EvolutionType.LEVEL_ITEM_DAY && itemDayBranch.extraInfo == 123,
                "item/day branch selector was not preserved");
        check(stoneBranch.type == EvolutionType.STONE && stoneBranch.extraInfo == 84,
                "stone branch selector was not preserved");
        check(nincadaMain.type == EvolutionType.LEVEL && nincadaMain.extraInfo == 1
                        && nincadaExtra.type == EvolutionType.LEVEL_IS_EXTRA,
                "Nincada's level threshold or Shedinja special evolution was modified");
        check(nincadaMain.to == ninjask && nincadaExtra.to == shedinja,
                "Nincada/Ninjask/Shedinja target species changed");
        check(extraEvolution.type == EvolutionType.LEVEL_CREATE_EXTRA && extraEvolution.extraInfo == 20,
                "extra evolution method was modified");
        System.out.println("진화 규칙 10개 검증 성공");
    }
}
