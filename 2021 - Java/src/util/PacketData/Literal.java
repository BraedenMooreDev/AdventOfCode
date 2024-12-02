package util.PacketData;

import java.util.List;

public class Literal extends Packet {

    private List<String> groups;

    public Literal(int stringLength, int version, List<String> groups) {
        super(stringLength, version, 4);
        this.groups = groups;
    }

    public long getValue() {

        if(value != -1L)
            return value;

        String binary = "";

        for(String group : groups) {
            binary += group;
        }

        value = Long.parseLong(binary, 2);
        return value;
    }

    public List<String> getGroups() { return groups; }

    @Override
    public String toString() {

        return getValue() + "";
    }
}