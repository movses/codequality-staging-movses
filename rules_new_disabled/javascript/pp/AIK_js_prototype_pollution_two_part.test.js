function assigmment(request) {
    const key = request.key;

    // ruleid: AIK_js_prototype_pollution_two_part
    const item1 = items[key];
    item1[request.subkey] = request.value;

    for (const key of request.keys) {
        // ruleid: AIK_js_prototype_pollution_two_part
        objectToModify = items[key];
    }
    objectToModify[request.subkey] = request.value;

    const item2 = items[key];
    // ok: AIK_js_prototype_pollution_two_part
    item2[request.subkey] = 1;

    const item3 = items[1];
    // ok: AIK_js_prototype_pollution_two_part
    item3[request.subkey] = request.value;

    const local = "1";
    const item3 = items[local];
    // ok: AIK_js_prototype_pollution_two_part
    item3[request.subkey] = request.value;
}
