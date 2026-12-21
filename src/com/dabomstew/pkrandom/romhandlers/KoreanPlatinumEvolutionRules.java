package com.dabomstew.pkrandom.romhandlers;

import com.dabomstew.pkrandom.pokemon.Evolution;
import com.dabomstew.pkrandom.pokemon.EvolutionType;
import com.dabomstew.pkrandom.pokemon.Pokemon;
import com.dabomstew.pkrandom.constants.Species;

/**
 * Evolution-table transformation used only for Korean Pokemon Platinum.
 * Existing targets and split-evolution selectors are retained.
 */
public final class KoreanPlatinumEvolutionRules {

    private KoreanPlatinumEvolutionRules() {
    }

    public static void apply(Pokemon[] pokemonList) {
        if (pokemonList == null) {
            return;
        }

        for (Pokemon pokemon : pokemonList) {
            if (pokemon == null || pokemon.evolutionsFrom.isEmpty()) {
                continue;
            }

            if (pokemon.number == Species.nincada) {
                // Lower Nincada's Ninjask threshold, but retain LEVEL_IS_EXTRA for Shedinja.
                for (Evolution evolution : pokemon.evolutionsFrom) {
                    if (evolution.type.usesLevel()
                            && evolution.type != EvolutionType.LEVEL_CREATE_EXTRA
                            && evolution.type != EvolutionType.LEVEL_IS_EXTRA) {
                        evolution.extraInfo = 1;
                    }
                }
                continue;
            }

            if (pokemon.evolutionsFrom.size() == 1) {
                // A single-path evolution can safely become a plain level-1 evolution.
                Evolution evolution = pokemon.evolutionsFrom.get(0);
                if (evolution.type == EvolutionType.LEVEL_CREATE_EXTRA
                        || evolution.type == EvolutionType.LEVEL_IS_EXTRA) {
                    continue;
                }
                evolution.type = EvolutionType.LEVEL;
                evolution.extraInfo = 1;
            } else {
                // Keep split-evolution selectors (time, gender, stats, etc.) intact,
                // but lower the numeric level threshold to 1 where the method stores one.
                for (Evolution evolution : pokemon.evolutionsFrom) {
                    if (evolution.type.usesLevel()
                            && evolution.type != EvolutionType.LEVEL_CREATE_EXTRA
                            && evolution.type != EvolutionType.LEVEL_IS_EXTRA) {
                        evolution.extraInfo = 1;
                    }
                }
            }
        }
    }
}
