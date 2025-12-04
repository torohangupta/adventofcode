// requires ######################
import fs from "fs";

const input = fs.readFileSync(`./adventofcode/input/4.txt`, `utf8`);

// start
(async () => {
    console.clear();
    const starttime = Date.now();

    // list processing
    const processedList = input.split(`\n`).map(line => line.split(``));

    console.log(`Part 1: ${pt1(processedList)}`);
    console.log(`Part 2: ${pt2(processedList)}`);

    console.log(`✔ Finished in ${Date.now() - starttime} ms`);
})();

function pt1(processedList) {
    let result_pt1 = 0;

    for (let i = 0; i < processedList.length; i++) {
        for (let j = 0; j < processedList[i].length; j++) {

            /** Splitting into search directions
             *          N
             *
             * W        *        E
             * 
             *          S
             */

            try {
                // search NORTH
                if (
                    processedList[i][j] == `X` &&
                    processedList[i][j - 1] == `M` &&
                    processedList[i][j - 2] == `A` &&
                    processedList[i][j - 3] == `S`
                ) result_pt1++;

            } catch { } try {
                // search NORTHEAST
                if (
                    processedList[i][j] == `X` &&
                    processedList[i + 1][j - 1] == `M` &&
                    processedList[i + 2][j - 2] == `A` &&
                    processedList[i + 3][j - 3] == `S`
                ) result_pt1++;

            } catch { } try {
                // search EAST
                if (
                    processedList[i][j] == `X` &&
                    processedList[i + 1][j] == `M` &&
                    processedList[i + 2][j] == `A` &&
                    processedList[i + 3][j] == `S`
                ) result_pt1++;

            } catch { } try {
                // search SOUTHEAST
                if (
                    processedList[i][j] == `X` &&
                    processedList[i + 1][j + 1] == `M` &&
                    processedList[i + 2][j + 2] == `A` &&
                    processedList[i + 3][j + 3] == `S`
                ) result_pt1++;

            } catch { } try {
                // search SOUTH
                if (
                    processedList[i][j] == `X` &&
                    processedList[i][j + 1] == `M` &&
                    processedList[i][j + 2] == `A` &&
                    processedList[i][j + 3] == `S`
                ) result_pt1++;

            } catch { } try {
                // search SOUTHWEST
                if (
                    processedList[i][j] == `X` &&
                    processedList[i - 1][j + 1] == `M` &&
                    processedList[i - 2][j + 2] == `A` &&
                    processedList[i - 3][j + 3] == `S`
                ) result_pt1++;

            } catch { } try {
                // search WEST
                if (
                    processedList[i][j] == `X` &&
                    processedList[i - 1][j] == `M` &&
                    processedList[i - 2][j] == `A` &&
                    processedList[i - 3][j] == `S`
                ) result_pt1++;

            } catch { } try {
                // search NORTHWEST
                if (
                    processedList[i][j] == `X` &&
                    processedList[i - 1][j - 1] == `M` &&
                    processedList[i - 2][j - 2] == `A` &&
                    processedList[i - 3][j - 3] == `S`
                ) result_pt1++;

            } catch { }
        }
    }

    return result_pt1;
}

function pt2(processedList) {
    let result_pt2 = 0;

    // 1318 too low

    /** Splitting into search directions
     *          N
     *
     * W        *        E
     * 
     *          S
     *
     *  - i +
     *  M   M  -
     *    A    j
     *  S   S  +
     */
    const mLocations = [
        // i, j 
        [-1, -1],   // NW
        // [0, -1],    // N
        [1, -1],    // NE
        // [1, 0],     // E
        [1, 1],     // SE
        // [0, 1],     // S
        [-1, 1],    // SW
        // [-1, 0]     // W
    ];

    // the sLocations are 180 degrees offset m locations
    const sLocations = [
        // i, j 
        [1, 1],     // SE
        // [0, 1],     // S
        [-1, 1],    // SW
        // [-1, 0],    // W
        [-1, -1],   // NW
        // [0, -1],    // N
        [1, -1],    // NE
        // [1, 0],     // E
    ];

    for (let i = 0; i < processedList.length; i++) {
        for (let j = 0; j < processedList[i].length; j++) {
            if (processedList[i][j] !== `A`) continue;

            let successfulxmasct = 0
            for (let k = 0; k < mLocations.length; k++) {
                let isM, isS;
                
                try {
                    isM = processedList[i + mLocations[k][0]][j + mLocations[k][1]] == `M`;
                    isS = processedList[i + sLocations[k][0]][j + sLocations[k][1]] == `S`;
                } catch { }
                if (!(isM && isS)) continue;

                // determine 180deg offset
                const offsetIndex = k + (sLocations.length / 2) < mLocations.length ? k + (sLocations.length / 2) : mLocations.length - k + (sLocations.length / 2);

                let offsetM, offsetS;
                try {
                    offsetM = processedList[i + sLocations[offsetIndex][0]][j + sLocations[offsetIndex][1]] == `S`;
                    offsetS = processedList[i + mLocations[offsetIndex][0]][j + mLocations[offsetIndex][1]] == `M`;
                } catch { }
                if (!(offsetM && offsetS)) continue;

                // console.log(`A: `, i, j)
                // console.log(`M: `, i + mLocations[k][0], j + mLocations[k][1])
                // console.log(`A: `, i, j)
                // console.log(`M: `, i + mLocations[k][0], j + mLocations[k][1])

                const p = processedList;
                console.log(`====`)
                console.log(p[i - 1][j - 1], p[i][j - 1], p[i + 1][j - 1])
                console.log(p[i - 1][j], p[i][j], p[i + 1][j])
                console.log(p[i - 1][j + 1], p[i][j + 1], p[i + 1][j + 1])
                console.log(`-----`)
                console.log(i - 1, j - 1, i, j - 1, i + 1, j - 1)
                console.log(i - 1, j, i, j, i + 1, j)
                console.log(i - 1, j + 1, i, j + 1, i + 1, j + 1)
                console.log(`====`)
                result_pt2++
            }
            // console.log()
        }
    }

    return result_pt2;
}
