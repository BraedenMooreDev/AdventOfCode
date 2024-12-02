package util;

import java.io.File;
import java.io.FileNotFoundException;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
import java.util.regex.MatchResult;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.stream.Collectors;

public class Handler {

    public static void printArray(Object[] arr) {

        for(int i = 0; i < arr.length; i++) {

            System.out.print(arr[i]);

            if(i < arr.length)
                System.out.print(", ");
        }
        System.out.print("\n");
    }

    public static List<String> applyRegex(String string, String regex) {

        return Pattern.compile(regex).matcher(string).results().map(MatchResult::group).collect(Collectors.toList());
    }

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
