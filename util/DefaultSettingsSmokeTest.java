import java.lang.reflect.Field;
import com.dabomstew.pkrandom.Settings;
import com.dabomstew.pkrandom.BatchRandomizationSettings;

public final class DefaultSettingsSmokeTest {
    private static Object value(String name) throws Exception {
        Field field = Settings.class.getDeclaredField(name);
        field.setAccessible(true);
        return field.get(new Settings());
    }

    private static void expect(String name, Object expected) throws Exception {
        Object actual = value(name);
        if (!expected.equals(actual)) {
            throw new AssertionError(name + ": expected " + expected + ", got " + actual);
        }
    }

    public static void main(String[] args) throws Exception {
        expect("baseStatisticsMod", Settings.BaseStatisticsMod.RANDOM);
        expect("typesMod", Settings.TypesMod.UNCHANGED);
        expect("abilitiesMod", Settings.AbilitiesMod.RANDOMIZE);
        expect("randomizeMovePowers", Boolean.TRUE);
        expect("randomizeMoveAccuracies", Boolean.FALSE);
        expect("randomizeMovePPs", Boolean.FALSE);
        expect("randomizeMoveTypes", Boolean.FALSE);
        expect("randomizeMoveCategory", Boolean.FALSE);
        expect("updateMoves", Boolean.FALSE);
        expect("updateMovesLegacy", Boolean.FALSE);
        expect("movesetsMod", Settings.MovesetsMod.COMPLETELY_RANDOM);
        expect("startWithGuaranteedMoves", Boolean.TRUE);
        expect("guaranteedMoveCount", Integer.valueOf(4));
        expect("evolutionsMod", Settings.EvolutionsMod.UNCHANGED);
        expect("trainersMod", Settings.TrainersMod.RANDOM);
        expect("trainersLevelModified", Boolean.TRUE);
        expect("trainersLevelModifier", Integer.valueOf(50));
        expect("wildPokemonMod", Settings.WildPokemonMod.RANDOM);
        expect("useMinimumCatchRate", Boolean.TRUE);
        expect("minimumCatchRateLevel", Integer.valueOf(3));
        expect("randomizeWildPokemonHeldItems", Boolean.TRUE);
        expect("tmsMod", Settings.TMsMod.RANDOM);
        expect("fieldItemsMod", Settings.FieldItemsMod.RANDOM);
        if (!new BatchRandomizationSettings().shouldGenerateLogFile()) {
            throw new AssertionError("batch randomization logs must be enabled by default");
        }
        System.out.println("기본 랜덤화 설정 24개 검증 성공");
    }
}
