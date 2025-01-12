const PrototypePollution: React.FC<Props> = ({ payload }) => {
  const deepCopy = (obj: unknown) => {
    if (!obj) return obj;

    const copied: Record<string, unknown> = {};

    for (const [key2, value2] of Object.entries(obj as unknown as object)) {
      switch (typeof value) {
        case "number":
        case "symbol":
        case "boolean":
        case "undefined":
          copied[key] = value;
          break;
        case "string":
          if (value.substr(0, 8) == "function") {
            const startBody = value.indexOf("{") + 1;
            const endBody = value.lastIndexOf("}");
            const startArgs = value.indexOf("(") + 1;
            const endArgs = value.indexOf(")");

            copied[key] = new Function(
              value.substring(startArgs, endArgs),
              value.substring(startBody, endBody)
            );
          } else {
            copied[key] = value;
          }
          break;
        case "object":
          // BEGIN prototype poisoning mitigation
          // if (key === '__proto__') {
          //   break;
          // }
          // END prototype poisoning mitigation
          // ruleid: AIK_js_prototype_pollution_recursive_func_call
          copied[key] = deepCopy(value);
      }
    }
    return copied;
  };

  const crafted = `{"__proto__":{"toJSON":"function(){${payload};return 1;};"},"foo":"bar"}`;
  try {
    const parsed = JSON.parse(crafted);
    const copied = deepCopy(parsed);
    JSON.stringify(copied); // JSON.stringify calls toJSON method under the hood
  } catch (e) {
    console.log(e);
  }

  return (
    <>
      <h2>RCE through the prototype pollution with:</h2>
      <div className={styles.code}>{crafted}</div>
    </>
  );
};


function _cloneObject(object) {
    if (object == null || typeof (object) != 'object' || typeof (object.nodeType) != 'undefined') {
      return object;
    }
    var temp = {};
    for (var key in object) {

        // ruleid: AIK_js_prototype_pollution_recursive_func_call
        temp[key] = _cloneObject(object[key]);
      
    }
}s