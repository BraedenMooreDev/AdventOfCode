package util.PacketData;

import java.util.ArrayList;
import java.util.List;

public abstract class Packet {

    public static List<Packet> allPackets = new ArrayList<>();

    protected long value = -1L;

    protected int stringLength;
    protected int version;
    protected int typeId;

    public Packet(int stringLength, int version, int typeId) {

        this.stringLength = stringLength;
        this.version = version;
        this.typeId = typeId;

        allPackets.add(this);
    }

    public long getValue() { return value; }

    public int getStringLength() { return stringLength; }
    public int getVersion() { return version; }
    public int getTypeId() { return typeId; }

    public static Packet parse(String str) {

        int originalLength = str.length();
        Packet packet = null;

        int version = Integer.parseInt(str.substring(0, 3), 2);
        str = str.substring(3);
        int typeId = Integer.parseInt(str.substring(0, 3), 2);
        str = str.substring(3);

        if(typeId == 4) { // Packet Is A Literal

            List<String> groups = new ArrayList<>();

            while(str.length() > 0) {

                if(str.startsWith("1")) {

                    groups.add(str.substring(1, 5));
                    str = str.substring(5);
                } else if(str.startsWith("0")) {

                    groups.add(str.substring(1, 5));
                    str = str.substring(5);
                    break;
                }
            }

            packet = new Literal(originalLength - str.length(), version, groups);

        } else { // Packet Is An Operator

            int lengthTypeId = Integer.parseInt(str.substring(0, 1));
            str = str.substring(1);

            int length;
            List<Packet> subPackets = new ArrayList<>();

            if(lengthTypeId == 0) {

                length = Integer.parseInt(str.substring(0, 15), 2);
                str = str.substring(15);
                int usedLength = length;

                while(usedLength > 0) {

                    Packet p = parse(str);
                    subPackets.add(p);
                    usedLength -= p.getStringLength();
                    str = str.substring(p.getStringLength());
                }

                packet = new Operator(originalLength - str.length(), version, typeId, lengthTypeId, length, subPackets);

            } else if(lengthTypeId == 1) {

                length = Integer.parseInt(str.substring(0, 11), 2);
                str = str.substring(11);

                while(subPackets.size() < length) {

                    Packet p = parse(str);
                    subPackets.add(p);
                    str = str.substring(p.getStringLength());
                }

                packet = new Operator(originalLength - str.length(), version, typeId, lengthTypeId, length, subPackets);

            }
        }

        return packet;
    }
}
