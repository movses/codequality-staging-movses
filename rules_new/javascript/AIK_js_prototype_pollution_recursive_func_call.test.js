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