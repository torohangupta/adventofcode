// requires ######################
import fs from "fs";

const input = fs.readFileSync(`./adventofcode/input/3.txt`, `utf8`);

// start
(async () => {
    console.clear();
    const starttime = Date.now();

    // list processing
    const processedList = input.split(`\n`);

    console.log(`Part 1: ${pt1(processedList)}`);
    console.log(`Part 2: ${pt2(processedList)}`);

    console.log(`✔ Finished in ${Date.now() - starttime} ms`);
})();

function pt1(processedList) {
    let result_pt1 = 0;

    const regex = /mul\(\d*,\d*\)/g;

    for (let i = 0; i < processedList.length; i++) {
        const functions = Array.from(processedList[i].matchAll(regex)).map(i => i[0]);
        for (let j = 0; j < functions.length; j++) {
            const operation = functions[j];
            const numbers = operation.replace(/[mul\(\)]*/g, ``).split(`,`);
            result_pt1 += numbers[0] * numbers[1]
        }
    }

    return result_pt1;
}

function pt2(processedList) {
    let result_pt2 = 0;

    const regex = /(mul\([\d,]+\)|do\(\)|don't\(\))/g;

    let enable = true;
    for (let i = 0; i < processedList.length; i++) {
        const functions = Array.from(processedList[i].matchAll(regex)).map(i => i[0]);

        for (let j = 0; j < functions.length; j++) {
            const operation = functions[j];
            if (operation == `don't()`) enable = false;
            if (operation == `do()`) { enable = true; continue };

            if (enable) {
                const numbers = operation.replace(/[mul\(\)]*/g, ``).split(`,`);
                result_pt2 += Number(numbers[0]) * Number(numbers[1]);
            }
        }
    }

    return result_pt2;
}