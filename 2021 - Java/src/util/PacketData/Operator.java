package util.PacketData;

import java.util.List;

public class Operator extends Packet {

    public static final String[] TYPES = {"SUM", "PRODUCT", "MIN", "MAX", "", "GREATER THAN", "LESS THAN", "EQUAL TO"};

    private int lengthTypeId;
    private int length;
    private List<Packet> subPackets;

    public Operator(int stringLength, int version, int typeId, int lengthTypeId, int length, List<Packet> subPackets) {
        super(stringLength, version, typeId);
        this.lengthTypeId = lengthTypeId;
        this.length = length;
        this.subPackets = subPackets;
    }

    public long getValue() {

        if(value != -1L)
            return value;

        long result = 0;

        switch(typeId) {

            case 0: // SUM

                for(Packet sub : subPackets)
                    result += sub.getValue();

                break;
            case 1: // PRODUCT

                result = 1;
                for(Packet sub : subPackets)
                    result *= sub.getValue();

                break;
            case 2: // MINIMUM

                result = Long.MAX_VALUE;
                for(Packet sub : subPackets) {
                    long val = sub.getValue();
                    if (val < result)
                        result = val;
                }

                break;
            case 3: // MAXIMUM

                result = Long.MIN_VALUE;
                for(Packet sub : subPackets) {
                    long val = sub.getValue();
                    if (val > result)
                        result = val;
                }

                break;
            case 5: // GREATER THAN

                result = subPackets.get(0).getValue() > subPackets.get(1).getValue() ? 1 : 0;
                break;
            case 6: // LESS THAN

                result = subPackets.get(0).getValue() < subPackets.get(1).getValue() ? 1 : 0;
                break;
            case 7: // EQUAL TO

                result = subPackets.get(0).getValue() == subPackets.get(1).getValue() ? 1 : 0;
                break;
        }

        value = result;
        return value;
    }

    public int getLengthTypeId() { return lengthTypeId; }
    public int getLength() { return length; }
    public List<Packet> getSubPackets() { return subPackets; }

    @Override
    public String toString() {

        String s = "[" + Operator.TYPES[typeId] + ": ";

        for(int i = 0; i < subPackets.size(); i++) {
            s += subPackets.get(i);

            if(i < subPackets.size() - 1)
                s += ", ";
        }

        s += "]";

        return s;
    }
}