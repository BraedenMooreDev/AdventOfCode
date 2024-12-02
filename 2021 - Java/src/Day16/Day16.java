package Day16;

import util.PacketData.*;
import util.Handler;

public class Day16 {

    public static void main(String[] args) throws Exception {

        String in = Handler.fileAsString(Integer.parseInt(Day16.class.getName().substring(3, Day16.class.getName().indexOf('.'))), "input.txt");
        in = in.replace("\n", "");

        String str = "";
        for(int i = 0; i < in.length(); i++)
            str += String.format("%4s", Integer.toBinaryString(Integer.parseInt((in.charAt(i) + ""), 16))).replace(" ", "0");

        Packet root = Packet.parse(str);

        System.out.println(root);
        System.out.println(root.getValue());
    }
}
