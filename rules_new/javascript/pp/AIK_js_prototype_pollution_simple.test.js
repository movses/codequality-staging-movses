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

function sanitiser(request) {
    if (request.key !== '__proto__') {
        // ok: AIK_js_prototype_pollution_simple
        item[request.key][request.subkey] = request.value;
    }
}

function edgeSafe(request) {
    // ok: AIK_js_prototype_pollution_simple
    item[request.key][request.subkey] = [];

    // ok: AIK_js_prototype_pollution_simple
    item[request.key][request.subkey] = {};

    // ok: AIK_js_prototype_pollution_simple
    item[request.key][request.subkey] += request.value;

    const key = `${request.day}-${request.week}`;
    // ok: AIK_js_prototype_pollution_simple
    item[key][request.subkey] = request.value;

    const key = request.keys.findIndex("test");
    // ok: AIK_js_prototype_pollution_simple
    item[key][request.subkey] = request.value;

    // ok: AIK_js_prototype_pollution_simple
    item[request.key][CONSTANT] = request.value;

    // ok: AIK_js_prototype_pollution_simple
    item[request.name][request.date + ''] = request.numeratorNum / request.denominatorNum * 100;

    // ok: AIK_js_prototype_pollution_simple
    item[key][request.subkey]= request.value ? 100000 : -100000;

    // but, ?? is not safe
    // ruleid: AIK_js_prototype_pollution_simple
    item.details[request.url][request.curSelector] = item.details[request.url][request.curSelector] ?? {};
}

// sample from snyk
// see: https://aikido-security.slack.com/archives/C04SH3YGLA3/p1719453626944739
function accumulate (results) {
  return results.reduce((acc, curr) => {
    let steps = Object.keys(acc)
    for (let i of steps) {
      let keysAtStep = Object.keys(acc[i])
      for (let key of keysAtStep){
        if (!curr[i].hasOwnProperty(key))
          continue
        if (!isNaN(acc[i][key])) {
          acc[i][key] += curr[i][key]
        } else if (Array.isArray(acc[i][key])) {
          // ruleid: AIK_js_prototype_pollution_simple
          acc[i][key] = curr[i][key].map( (x, idx) => acc[i][key][idx] + x)
        }
      }
    }
    return acc
  })
}
