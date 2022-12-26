use std::collections::HashMap;
use std::fs::File;
use std::io::{BufReader, BufRead};

#[allow(unused)]

pub fn solve1() -> i32 {

    let input = File::open("input/day3.txt");
    let read = match input {
        Ok(input) => BufReader::new(input),
        Err(error) => panic!("Problem opening file, {}", error)
    };

    let mut homes: HashMap<(i32, i32), i32> = HashMap::new();
    let mut x: i32 = 0;
    let mut y: i32 = 0;
    let mut unique = 0;
    homes.insert((x, y), 1);

    for buf_line in read.lines() {

        let line = match buf_line {
            Ok(line) => line,
            Err(error) => panic!("Line read error: {}", error)
        };

        for step in line.chars() {
            match step {
                '>' => x += 1,
                '<' => x -= 1,
                '^' => y += 1,
                'v' => y -= 1,
                _ => panic!("Invalid character")
            }

            let coord = (x, y);
            
            match homes.get_mut(&coord) {
                Some(count) => *count += 1,
                None => {
                    homes.insert(coord, 1);
                    unique += 1;
                }
            }
        }
    }

    unique
}

pub fn solve2() -> i32 {

    let input = File::open("input/day3.txt");
    let read = match input {
        Ok(input) => BufReader::new(input),
        Err(error) => panic!("Problem opening file, {}", error)
    };

    struct Santa {
        x: i32,
        y: i32
    }

    let mut homes: HashMap<(i32, i32), i32> = HashMap::new();

    let mut santa = Santa { x: 0, y: 0 };
    let mut robot = Santa { x: 0, y: 0 };

    let mut real: bool = true;

    let mut unique = 1;
    homes.insert((0, 0), 2);

    for buf_line in read.lines() {

        let line = match buf_line {
            Ok(line) => line,
            Err(error) => panic!("Line read error: {}", error)
        };

        for step in line.chars() {

            let coord = match real {
                true => {

                    match step {
                        '>' => santa.x += 1,
                        '<' => santa.x -= 1,
                        '^' => santa.y += 1,
                        'v' => santa.y -= 1,
                        _ => panic!("Invalid character")
                    }
        
                    real = false;
                    (santa.x, santa.y)
                },
                false => {

                    match step {
                        '>' => robot.x += 1,
                        '<' => robot.x -= 1,
                        '^' => robot.y += 1,
                        'v' => robot.y -= 1,
                        _ => panic!("Invalid character")
                    }
        
                    real = true;
                    (robot.x, robot.y)
                }
            };
            
            match homes.get_mut(&coord) {
                Some(count) => *count += 1,
                None => {
                    homes.insert(coord, 1);
                    unique += 1;
                }
            }
        }
    }

    unique
}
