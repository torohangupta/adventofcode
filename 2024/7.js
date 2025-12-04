// requires ######################
import fs from "fs";

const input = fs.readFileSync(`./adventofcode/input/7.txt`, `utf8`);

// start
(async () => {
    console.clear();
    const starttime = Date.now();

    // list processing
    const processedList = input.split(`\n`).map(l => [Number(l.split(`: `)[0]), l.split(`: `)[1].split(` `).map(v => Number(v))]);

    console.log(`Part 1: ${pt1(processedList)}`);
    console.log(`Part 2: ${pt2(processedList)}`);

    console.log(`✔ Finished in ${Date.now() - starttime} ms`);
})();

function pt1(input) {
    let result_pt1 = 0;

    const createFunc = (arr, nextVal) => {
        // console.log(arr)
        let updatedArr = []
        arr.forEach(ae => {
            updatedArr.push([...ae, nextVal, `*`], [...ae, nextVal, `+`])
        });
        return updatedArr
    }

    const activeIndex = input[4];

    const opsCt = Math.pow(2, activeIndex[1].length - 1);

    let functionsArray = Array.from({ length: opsCt }, (v, i) => [activeIndex[1][0], i % 2 ? `*` : `+`])
    for (let i = 1; i < activeIndex[1].length; i++) {
        functionsArray = createFunc(functionsArray, activeIndex[1][i])
        // functionsArray.push());
    }

    functionsArray = functionsArray.map(fa => {
        fa[fa.length - 1] = null;
        return fa.filter(v => v != null).join(``).replaceAll(`'`, ``)
    })

    // console.log(functionsArray)

    // const functions = Array.from(new Set(functionsArray));
    const functions = functionsArray;

    console.log(functions.length)

    const solution = activeIndex[0];
    let foundSolution = false;

    for (let i = 0; i < functions.length; i++) {
        if (foundSolution) continue;
        const calc = eval(functions[i]);

        if (calc == solution) foundSolution = true;
        if (foundSolution) console.log(`========`)
        // console.log(functions[i], calc, foundSolution)
    }

    // if ()



    // console.log(functions)
    console.log(opsCt)
    // const operationsCount = 
    // const activeIndex = input[78];

    console.log(activeIndex)

    return result_pt1;
}

function pt2(input) {
    let result_pt2 = 0;


    return result_pt2;
};
