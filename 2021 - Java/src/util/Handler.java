package util;

import java.io.File;
import java.io.FileNotFoundException;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.Scanner;

public class Handler {

    public static String fileAsString(int day, String filename) {

        String content = "";

        File f = new File(Paths.get("src", "Day" + day, filename).toAbsolutePath().toString());

        try {

            Scanner scanner = new Scanner(f);

            while(scanner.hasNextLine())
                content += scanner.nextLine() + "\n";

        } catch(FileNotFoundException e) {}

        return content;
    }

    public static ArrayList<String> fileAsStringArr(int day, String filename) {

        ArrayList<String> content = new ArrayList<>();

        File f = new File(Paths.get("src", "Day" + day, filename).toAbsolutePath().toString());

        try {

            Scanner scanner = new Scanner(f);

            while(scanner.hasNextLine())
                content.add(scanner.nextLine());

        } catch(FileNotFoundException e) {}

        return content;
    }

    public static ArrayList<Integer> fileAsIntegerArr(int day, String filename) {

        ArrayList<Integer> content = new ArrayList<>();

        File f = new File(Paths.get("src", "Day" + day, filename).toAbsolutePath().toString());

        try {

            Scanner scanner = new Scanner(f);

            while(scanner.hasNextLine())
                content.add(Integer.parseInt(scanner.nextLine()));

        } catch(FileNotFoundException | NumberFormatException e) {}

        return content;
    }
}
