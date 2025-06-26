const items = {};

function assigmment1(request) {
    const key = request.key;

    const item1 = items[key];
    // ruleid: AIK_js_prototype_pollution_two_part
    item1[request.subkey] = request.value;
}

function assigmment2(request) {
    for (const key of request.keys) {
        objectToModify = items[key];
    }
    // ruleid: AIK_js_prototype_pollution_two_part
    objectToModify[request.subkey] = request.value;
}

function safeAssigment(request) {
    const item2 = items[request.key];
    // ok: AIK_js_prototype_pollution_two_part
    item2[request.subkey] = 1;

    const item3 = items[1];
    // ok: AIK_js_prototype_pollution_two_part
    item3[request.subkey] = request.value;
}


function edgeSafe(request) {
    const item = items[request.key];

    // ruleid: AIK_js_prototype_pollution_two_part
    item[request.subkey] = request.value;

    // ok: AIK_js_prototype_pollution_two_part
    item[request.subkey] = {};

    // ok: AIK_js_prototype_pollution_two_part
    item[request.subkey] += request.value;

    // ok: AIK_js_prototype_pollution_two_part
    item[CONSTANT] = request.value;

    // ok: AIK_js_prototype_pollution_two_part
    item[request.date + ''] = request.numeratorNum / request.denominatorNum * 100;

    // ok: AIK_js_prototype_pollution_two_part
    item[request.curSelector] = request.value ? 100000 : -100000;

    // edge of edge case
    // ruleid: AIK_js_prototype_pollution_two_part
    item[request.curSelector] = item[request.url][request.curSelector] ?? {};
}
