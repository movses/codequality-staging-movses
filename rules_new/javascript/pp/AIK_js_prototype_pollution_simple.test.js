function base(request) {
    // 1) PP: any property to any value
    // ruleid: AIK_js_prototype_pollution_simple
    item[request.key][request.subkey] = request.value;

    // 2) no PP: constant value to any property
    // ok: AIK_js_prototype_pollution_simple
    item[request.key][request.subkey] = 1;

    // 3) no PP: any value to predifined value
    // ok: AIK_js_prototype_pollution_simple
    item[request.key]["subkey"] = request.value;

    // 4) no PP: constant value to predifined property
    // ok: AIK_js_prototype_pollution_simple
    item[request.key]["subkey"] = 1;

    // ok: AIK_js_prototype_pollution_simple
    item["key"]["subkey"] = request.value;
}

function assigmment(request) {
    const key = request.key;

    // ruleid: AIK_js_prototype_pollution_simple
    const item1 = items[key];
    item1[request.subkey] = request.value;

    for (const key of request.keys) {
        // ruleid: AIK_js_prototype_pollution_simple
        objectToModify = items[key];
    }
    objectToModify[request.subkey] = request.value;

    const item2 = items[key];
    // ok: AIK_js_prototype_pollution_simple
    item2[request.subkey] = 1;

    const item3 = items[1];
    // ok: AIK_js_prototype_pollution_simple
    item3[request.subkey] = request.value;

    const local = "1";
    const item3 = items[local];
    // ok: AIK_js_prototype_pollution_simple
    item3[request.subkey] = request.value;
}

function sanitiser(request) {
    if (request.key !== '__proto__') {
        // ok: AIK_js_prototype_pollution_simple
        item[request.key][request.subkey] = request.value;
    }
}