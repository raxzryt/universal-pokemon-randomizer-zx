package com.dabomstew.pkrandom.pokemon;

public class EvolutionUpdate implements Comparable<EvolutionUpdate> {

    private Pokemon from, to;
    private String fromName, toName;
    private EvolutionType type;
    private String extraInfo;
    private boolean condensed;
    private boolean additional;


    public EvolutionUpdate(Pokemon from, Pokemon to, EvolutionType type, String extraInfo, boolean condensed, boolean additional) {
        this.from = from;
        this.to = to;
        fromName = from.fullName();
        toName = to.fullName();
        this.type = type;
        this.extraInfo = extraInfo;
        this.condensed = condensed;
        this.additional = additional;
    }

    public boolean isCondensed() {
        return condensed;
    }

    @Override
    public boolean equals(Object obj) {
        if (this == obj)
            return true;
        if (obj == null)
            return false;
        if (getClass() != obj.getClass())
            return false;
        EvolutionUpdate other = (EvolutionUpdate) obj;
        return from == other.from && to == other.to && type == other.type;
    }

    @Override
    public int compareTo(EvolutionUpdate o) {
        if (this.from.number < o.from.number) {
            return -1;
        } else if (this.from.number > o.from.number) {
            return 1;
        } else return Integer.compare(this.to.number, o.to.number);
    }

    @Override
    public String toString() {
        switch (type) {
            case LEVEL:
                if (condensed) {
                    String formatLength = this.additional ? "%-15s" : "%-20s";
                    return String.format("%-15s 진화 조건: %s최소 레벨 %s에서 %s",
                            fromName, additional ? "추가로 " : "", extraInfo, toName);
                } else {
                    return String.format("%-15s -> %-15s (레벨 %s)", fromName, toName, extraInfo);
                }
            case STONE:
                return String.format("%-15s -> %-15s (진화 아이템: %s)", fromName, toName, extraInfo);
            case HAPPINESS:
                return String.format("%-15s -> %-15s (친밀도 상승)", fromName, toName);
            case LEVEL_ITEM_DAY:
                return String.format("%-15s -> %-15s (아이템을 지닌 상태로 낮에 레벨업)", fromName, toName);
            case LEVEL_WITH_OTHER:
                return String.format("%-15s -> %-15s (%s와 함께 있을 때 레벨업)", fromName, toName, extraInfo);
            default:
                return "";
        }
    }
}
