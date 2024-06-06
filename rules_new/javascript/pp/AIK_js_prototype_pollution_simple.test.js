function baseCases(request) {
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


function sanitiser(request) {
    if (request.key !== '__proto__') {
        // ok: AIK_js_prototype_pollution_simple
        item[request.key][request.subkey] = request.value;
    }
}