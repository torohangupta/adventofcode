// requires ######################
import fs from "fs";

const input = fs.readFileSync(`./adventofcode/input/6.txt`, `utf8`);

// start
(async () => {
    console.clear();
    const starttime = Date.now();

    // list processing
    const processedList = input.split(`\n`).map(l => l.split(``));

    console.log(`Part 1: ${pt1(processedList)}`);
    console.log(`Part 2: ${pt2(processedList)}`);

    console.log(`✔ Finished in ${Date.now() - starttime} ms`);
})();

function pt1(input) {
    let result_pt1 = 0;

    let xLoc = 0;
    let yLoc = 0;
    for (let y = 0; y < input.length; y++) {
        if (!input[y].includes(`^`)) continue;
        // console.log(input[y])
        yLoc = y;
        xLoc = input[y].indexOf(`^`);
    }
    // console.log(xLoc, yLoc)
    // console.log(input[yLoc][xLoc])


    const directionArr = [`N`, `E`, `S`, `W`];
    let direction = `N`;
    let visitedArr = [];
    // let validPosition = true;

    // count initial position
    // result_pt1++;
    visitedArr.push(JSON.stringify([xLoc, yLoc]))

    const xWindow = 4;
    const yWindow = 3;


    const iid = setInterval(async () => {
        // try {
        //     const i = input;
        //     const x = xLoc;
        //     const y = yLoc;

        //     console.clear();
        //     try {
        //         console.log(
        //             `${i[y - 2][x - 4] || ` `}${i[y - 2][x - 3] || ` `}${i[y - 2][x - 2] || ` `}${i[y - 2][x - 1] || ` `}${i[y - 2][x] || ` `}${i[y - 2][x + 1] || ` `}${i[y - 2][x + 2] || ` `}${i[y - 2][x + 3] || ` `}${i[y - 2][x + 4] || ` `}\n` +
        //             `${i[y - 1][x - 4] || ` `}${i[y - 1][x - 3] || ` `}${i[y - 1][x - 2] || ` `}${i[y - 1][x - 1] || ` `}${i[y - 1][x] || ` `}${i[y - 1][x + 1] || ` `}${i[y - 1][x + 2] || ` `}${i[y - 1][x + 3] || ` `}${i[y - 1][x + 4] || ` `}\n` +
        //             `${i[y][x - 4] || ` `}${i[y][x - 3] || ` `}${i[y][x - 2] || ` `}${i[y][x - 1] || ` `}O${i[y][x + 1] || ` `}${i[y][x + 2] || ` `}${i[y][x + 3] || ` `}${i[y][x + 4] || ` `}\n` +
        //             `${i[y + 1][x - 4] || ` `}${i[y + 1][x - 3] || ` `}${i[y + 1][x - 2] || ` `}${i[y + 1][x - 1] || ` `}${i[y + 1][x] || ` `}${i[y + 1][x + 1] || ` `}${i[y + 1][x + 2] || ` `}${i[y + 1][x + 3] || ` `}${i[y + 1][x + 4] || ` `}\n` +
        //             `${i[y + 2][x - 4] || ` `}${i[y + 2][x - 3] || ` `}${i[y + 2][x - 2] || ` `}${i[y + 2][x - 1] || ` `}${i[y + 2][x] || ` `}${i[y + 2][x + 1] || ` `}${i[y + 2][x + 2] || ` `}${i[y + 2][x + 3] || ` `}${i[y + 2][x + 4] || ` `}`
        //         );
        //     } catch { }
        //     console.log(`\nD: ${direction}`)

        //     // (xWindow-1)/2

        //     // let outArr = [];
        //     // for (let yOut = -yWindow; yOut < yWindow; yOut++) {
        //     //     // outArr[yOut + yWindow] = [];
        //     //     for (let xOut = -xWindow; xOut < xWindow; xOut++) {
        //     //         // outArr[yOut + yWindow][xOut + xWindow] = ``;

        //     //         console.log(yOut + yWindow, xOut + xWindow)
        //     //         // console.log(outArr[yOut + yWindow][xOut + xWindow])
        //     //         outArr[yOut + yWindow][xOut + xWindow] = input[yOut][xOut];
        //     //     }
        //     // }
        //     // console.log(`here`)
        //     // console.log(outArr.map(x => x.join(``)).join(`\n`))

        //     if (direction == `N` && input[yLoc - 1][xLoc] == undefined) return clearInterval(iid);
        //     if (direction == `E` && input[yLoc][xLoc + 1] == undefined) return clearInterval(iid);
        //     if (direction == `S` && input[yLoc + 1][xLoc] == undefined) return clearInterval(iid);
        //     if (direction == `W` && input[yLoc][xLoc - 1] == undefined) return clearInterval(iid);




        //     if (direction == `N` && (input[yLoc - 1][xLoc] == `.` || input[yLoc - 1][xLoc] == `^`)) {
        //         yLoc--;
        //         visitedArr.push(JSON.stringify([xLoc, yLoc]))
        //         console.log(input[yLoc][xLoc], direction, JSON.stringify([xLoc, yLoc]))
        //     } else if (direction == `E` && (input[yLoc][xLoc + 1] == `.` || input[yLoc][xLoc + 1] == `^`)) {
        //         xLoc++;
        //         visitedArr.push(JSON.stringify([xLoc, yLoc]))
        //         console.log(input[yLoc][xLoc], direction, JSON.stringify([xLoc, yLoc]))
        //     } else if (direction == `S` && (input[yLoc + 1][xLoc] == `.` || input[yLoc + 1][xLoc] == `^`)) {
        //         yLoc++;
        //         visitedArr.push(JSON.stringify([xLoc, yLoc]))
        //         console.log(input[yLoc][xLoc], direction, JSON.stringify([xLoc, yLoc]))
        //     } else if (direction == `W` && (input[yLoc][xLoc - 1] == `.` || input[yLoc][xLoc - 1] == `^`)) {
        //         xLoc--;
        //         visitedArr.push(JSON.stringify([xLoc, yLoc]))
        //         console.log(input[yLoc][xLoc], direction, JSON.stringify([xLoc, yLoc]))
        //     } else {
        //         if (direction == `N`) direction = `E`;
        //         else if (direction == `E`) direction = `S`;
        //         else if (direction == `S`) direction = `W`;
        //         else if (direction == `W`) direction = `N`;
        //         // else throw new Error();
        //         // direction = directionArr[directionArr.indexOf(direction) + 1 == directionArr.length ? directionArr.length - directionArr.indexOf(direction) + 1 : directionArr.indexOf(direction) + 1];
        //         visitedArr.push(JSON.stringify([xLoc, yLoc]))
        //         console.log(input[yLoc][xLoc], direction, JSON.stringify([xLoc, yLoc]))
        //     }

        //     console.log(visitedArr.length)
        //     // if (visitedArr.length > 20) break

        // } catch (e) {
        //     // validPosition == false
        //     return clearInterval(iid);
        // }
    }, 1);

    while (true) {
        try {
            const i = input;
            const x = xLoc;
            const y = yLoc;

            // console.clear();
            // try {
            //     console.log(
            //         `${i[y - 2][x - 4] || ` `}${i[y - 2][x - 3] || ` `}${i[y - 2][x - 2] || ` `}${i[y - 2][x - 1] || ` `}${i[y - 2][x] || ` `}${i[y - 2][x + 1] || ` `}${i[y - 2][x + 2] || ` `}${i[y - 2][x + 3] || ` `}${i[y - 2][x + 4] || ` `}\n` +
            //         `${i[y - 1][x - 4] || ` `}${i[y - 1][x - 3] || ` `}${i[y - 1][x - 2] || ` `}${i[y - 1][x - 1] || ` `}${i[y - 1][x] || ` `}${i[y - 1][x + 1] || ` `}${i[y - 1][x + 2] || ` `}${i[y - 1][x + 3] || ` `}${i[y - 1][x + 4] || ` `}\n` +
            //         `${i[y][x - 4] || ` `}${i[y][x - 3] || ` `}${i[y][x - 2] || ` `}${i[y][x - 1] || ` `}O${i[y][x + 1] || ` `}${i[y][x + 2] || ` `}${i[y][x + 3] || ` `}${i[y][x + 4] || ` `}\n` +
            //         `${i[y + 1][x - 4] || ` `}${i[y + 1][x - 3] || ` `}${i[y + 1][x - 2] || ` `}${i[y + 1][x - 1] || ` `}${i[y + 1][x] || ` `}${i[y + 1][x + 1] || ` `}${i[y + 1][x + 2] || ` `}${i[y + 1][x + 3] || ` `}${i[y + 1][x + 4] || ` `}\n` +
            //         `${i[y + 2][x - 4] || ` `}${i[y + 2][x - 3] || ` `}${i[y + 2][x - 2] || ` `}${i[y + 2][x - 1] || ` `}${i[y + 2][x] || ` `}${i[y + 2][x + 1] || ` `}${i[y + 2][x + 2] || ` `}${i[y + 2][x + 3] || ` `}${i[y + 2][x + 4] || ` `}`
            //     );
            // } catch { }
            // console.log(`\nD: ${direction}`)

            // (xWindow-1)/2

            // let outArr = [];
            // for (let yOut = -yWindow; yOut < yWindow; yOut++) {
            //     // outArr[yOut + yWindow] = [];
            //     for (let xOut = -xWindow; xOut < xWindow; xOut++) {
            //         // outArr[yOut + yWindow][xOut + xWindow] = ``;

            //         console.log(yOut + yWindow, xOut + xWindow)
            //         // console.log(outArr[yOut + yWindow][xOut + xWindow])
            //         outArr[yOut + yWindow][xOut + xWindow] = input[yOut][xOut];
            //     }
            // }
            // console.log(`here`)
            // console.log(outArr.map(x => x.join(``)).join(`\n`))

            if (direction == `N` && input[yLoc - 1][xLoc] == undefined) break;
            if (direction == `E` && input[yLoc][xLoc + 1] == undefined) break;
            if (direction == `S` && input[yLoc + 1][xLoc] == undefined) break;
            if (direction == `W` && input[yLoc][xLoc - 1] == undefined) break;




            if (direction == `N` && (input[yLoc - 1][xLoc] == `.` || input[yLoc - 1][xLoc] == `^`)) {
                yLoc--;
                visitedArr.push(JSON.stringify([xLoc, yLoc]))
                // console.log(input[yLoc][xLoc], direction, JSON.stringify([xLoc, yLoc]))
            } else if (direction == `E` && (input[yLoc][xLoc + 1] == `.` || input[yLoc][xLoc + 1] == `^`)) {
                xLoc++;
                visitedArr.push(JSON.stringify([xLoc, yLoc]))
                // console.log(input[yLoc][xLoc], direction, JSON.stringify([xLoc, yLoc]))
            } else if (direction == `S` && (input[yLoc + 1][xLoc] == `.` || input[yLoc + 1][xLoc] == `^`)) {
                yLoc++;
                visitedArr.push(JSON.stringify([xLoc, yLoc]))
                // console.log(input[yLoc][xLoc], direction, JSON.stringify([xLoc, yLoc]))
            } else if (direction == `W` && (input[yLoc][xLoc - 1] == `.` || input[yLoc][xLoc - 1] == `^`)) {
                xLoc--;
                visitedArr.push(JSON.stringify([xLoc, yLoc]))
                // console.log(input[yLoc][xLoc], direction, JSON.stringify([xLoc, yLoc]))
            } else {
                if (direction == `N`) direction = `E`;
                else if (direction == `E`) direction = `S`;
                else if (direction == `S`) direction = `W`;
                else if (direction == `W`) direction = `N`;
                // else throw new Error();
                // direction = directionArr[directionArr.indexOf(direction) + 1 == directionArr.length ? directionArr.length - directionArr.indexOf(direction) + 1 : directionArr.indexOf(direction) + 1];
                visitedArr.push(JSON.stringify([xLoc, yLoc]))
                // console.log(input[yLoc][xLoc], direction, JSON.stringify([xLoc, yLoc]))
            }

            // console.log(visitedArr.length)
            // if (visitedArr.length > 20) break

        } catch (e) {
            // validPosition == false
            break;
        }
    }

    result_pt1 = Array.from(new Set(visitedArr)).length;

    // console.log(`done`)

    return result_pt1;
}

function pt2(input) {
    let result_pt2 = 0;


    return result_pt2;
};
