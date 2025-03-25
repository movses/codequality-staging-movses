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
          // ok: AIK_js_prototype_pollution_recursive_func_call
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

        // ok: AIK_js_prototype_pollution_recursive_func_call
        temp[key] = _cloneObject(object[key]);
      
    }
}

function recursivePollute(target, source) {
  for (let key in source) {
    if (typeof source[key] === 'object' && source[key] !== null) {
      // ruleid: AIK_js_prototype_pollution_recursive_func_call
      recursivePollute(target[key], source[key]);
    }
    
    target[key] = source[key];
  }
}


function merge(dst, src) {
  for (let key in src) {
      if (!src.hasOwnProperty(key)) continue;
      if (isObject(dst[key])) {
          // ruleid: AIK_js_prototype_pollution_recursive_func_call
          merge(dst[key], src[key]);
      } else {
          dst[key] = src[key];
      }
  }
}

function mergeTry(a, b) {
  for (var attr in b) {
      if (isObject(a[attr]) && isObject(b[attr])) {
          // ruleid: AIK_js_prototype_pollution_recursive_func_call
          mergeTry(a[attr], b[attr]);
      } else {
          try {
              a[attr] = b[attr];
              throw 'myException';
          } catch (e){
          }
      }
  }
  return a;
}

function mergeConstVariation(dst, src) {
  for (const [key, value] of Object.entries(src)) {
      if (isObject(dst[key])) {
          // ruleid: AIK_js_prototype_pollution_recursive_func_call
          mergeConstVariation(dst[key], value);
      } else {
          dst[key] = value;
      }
  }
}


function deepMixIn (dest, source) {
  if (source) {
    for (var key in source) {
      const value = source[key]
      const existing = dest[key]
      if (isPlainObject(value) && isPlainObject(existing)) {
        // ruleid: AIK_js_prototype_pollution_recursive_func_call
        deepMixIn(existing, value)
      } else {
        dest[key] = value
      }
    }
  }
  return dest
}

function deepMerge(obj1, obj2) {
  for (let key in obj2) {
      if (typeof obj1[key] === 'object' && typeof obj2[key] === 'object') {
        // ruleid: AIK_js_prototype_pollution_recursive_func_call
        deepMerge(obj1[key], obj2[key]);
      } else {
        obj1[key] = obj2[key];
      }
  }
}

function isPlainObject(obj) {
  return Object.prototype.toString.call(obj) === "[object Object]";
}

function extend(target, ...sources) {
  if (typeof target !== 'object' || target === null) {
    target = {};
  }

  for (const source of sources) {
    if (source == null) continue;

    for (const key in source) {
      const src = target[key];
      const copy = source[key];

      if (target === copy) continue;

      if (isPlainObject(copy)) {
        const clone = isPlainObject(src) ? src : {};
        // ruleid: AIK_js_prototype_pollution_recursive_func_call
        target[key] = extend(clone, source[key]);
      } else {
        target[key] = copy;
      }
    }
  }

  return target;
}

const obj1 = JSON.parse('{"name": "Alice", "__proto__": {"asd1234567": "asd"}, "address": {"city": "New York"}}');
const obj2 = JSON.parse('{"age": 30, "address": {"state": "NY"}, "email": "alice@example.com"}');

console.log("Deep Merge:");
const deepResult = extend({}, obj1, obj2);
console.log(deepResult);