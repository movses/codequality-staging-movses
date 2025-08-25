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
          // This assigment would not cause the global prototype to be altered.
          // User input iterates via key and value here. User input would only realize the following in this assignment: copied["__proto__"] = "bar", which would have no effect on the global prototype chain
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
        // See line 37-39. Same as above: this assigment would not cause the global prototype to be altered.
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

function mergeRecursively<T1, T2>(
  origin: T1,
  newComer: T2,
  compareFn?: (prop1: T1[keyof T1], prop2: T2[keyof T2], propName: keyof T1) => any,
): (T1 & T2) | T2 {
  // always return newComer if its not an object
  if (!isPlainObject(newComer)) return newComer
  // define newObject to merge all values upon
  let newObject = {} as (T1 & T2) | T2
  if (isPlainObject(origin)) {
    const props = Object.getOwnPropertyNames(origin)
    const symbols = Object.getOwnPropertySymbols(origin)
    newObject = [...props, ...symbols].reduce(
      (carry, key) => {
        // Skip __proto__ properties to prevent prototype poisoning
        if (key === '__proto__') return carry
        const targetVal = origin[key as string]
        if (
          (!isSymbol(key) && !Object.getOwnPropertyNames(newComer).includes(key)) ||
          (isSymbol(key) && !Object.getOwnPropertySymbols(newComer).includes(key))
        ) {
          assignProp(
            carry as Record<string | number | symbol, unknown>,
            key as string,
            targetVal,
            origin,
          )
        }
        return carry
      },
      {} as (T1 & T2) | T2,
    )
  }
  // newObject has all properties that newComer hasn't
  const props = Object.getOwnPropertyNames(newComer)
  const symbols = Object.getOwnPropertySymbols(newComer)
  const result = [...props, ...symbols].reduce((carry, key) => {
    // Skip __proto__ properties to prevent prototype poisoning
    if (key === '__proto__') return carry
    // re-define the origin and newComer as targetVal and newVal
    let newVal = newComer[key as string]
    const targetVal = isPlainObject(origin) ? origin[key as string] : undefined
    // When newVal is an object do the merge recursively
    if (targetVal !== undefined && isPlainObject(newVal)) {
      newVal = mergeRecursively(targetVal as any, newVal as any, compareFn)
    }
    const propToAssign = compareFn ? compareFn(targetVal as any, newVal as any, key as any) : newVal
    assignProp(
      carry as Record<string | number | symbol, unknown>,
      key as string,
      propToAssign,
      newComer,
    )
    return carry
  }, newObject)
  return result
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

// From: https://github.com/Roland-s-Demo-Org/Angular10-InsecureApp/blob/main/src/app/prototype-pollution/prototype-pollution.component.ts
export class PrototypePollutionComponent {
  jsonInput = '';
  assignInput = '';
  spreadInput = '';
  propertyPath = '';
  propertyValue = '';
  queryString = '';
  
  mergeResult: any = {};
  queryResult: any = {};
  pollutionCheck = '';

  // VULNÉRABLE: Deep merge sans protection - DÉTECTÉ
  deepMerge(target: any, source: any): any {
    for (const key in source) {
      // FLAG: No prototype pollution protection
      if (source[key] && typeof source[key] === 'object') {
        target[key] = target[key] || {};
        // ruleid: AIK_js_prototype_pollution_recursive_func_call
        this.deepMerge(target[key], source[key]);
      } else {
        target[key] = source[key]; // Permet __proto__ pollution
      }
    }
    return target;
  }

  testDeepMerge() {
    try {
      const source = JSON.parse(this.jsonInput);
      this.mergeResult = {};
      this.deepMerge(this.mergeResult, source);
    } catch (e) {
      this.mergeResult = { error: 'JSON invalide' };
    }
  }

  // VULNÉRABLE: Object.assign - DÉTECTÉ
  testObjectAssign() {
    try {
      const source = JSON.parse(this.assignInput);
      const target = {};
      
      // FLAG: Object.assign with user input
      Object.assign(target, source);
      
      // Test aussi avec multiple sources
      const result = Object.assign({}, target, source);
    } catch (e) {
      console.error('Erreur:', e);
    }
  }

  // VULNÉRABLE: Spread operator - DÉTECTÉ
  testSpreadOperator() {
    try {
      const source = JSON.parse(this.spreadInput);
      
      // FLAG: Spread with user input
      const merged = {...source};
      const merged2 = {...{}, ...source};
      
      // Aussi vulnérable
      const arr = [...[source]];
    } catch (e) {
      console.error('Erreur:', e);
    }
  }

  // VULNÉRABLE: Set nested property - DÉTECTÉ
  setNestedProperty(obj: any, path: string, value: any): void {
    const keys = path.split('.');
    let current = obj;
    
    for (let i = 0; i < keys.length - 1; i++) {
      // FLAG: Dynamic property access without validation
      if (!current[keys[i]]) {
        current[keys[i]] = {};
      }
      current = current[keys[i]];
    }
    
    // Permet de set __proto__ ou constructor
    current[keys[keys.length - 1]] = value;
  }

  testSetProperty() {
    const obj = {};
    this.setNestedProperty(obj, this.propertyPath, this.propertyValue);
    console.log('Property set:', obj);
  }

  // VULNÉRABLE: Parse query string - DÉTECTÉ
  parseQueryString(query: string): any {
    const params: any = {};
    const pairs = query.split('&');
    
    for (const pair of pairs) {
      const [key, value] = pair.split('=');
      // FLAG: Setting nested properties from user input
      this.setNestedProperty(params, decodeURIComponent(key), decodeURIComponent(value || ''));
    }
    
    return params;
  }

  testParseQuery() {
    this.queryResult = this.parseQueryString(this.queryString);
  }

  // VULNÉRABLE: Clone sans protection - DÉTECTÉ
  unsafeClone(obj: any): any {
    if (obj === null || typeof obj !== 'object') return obj;
    
    const cloned: any = {};
    for (const key in obj) {
      // FLAG: Cloning without prototype check
      cloned[key] = this.unsafeClone(obj[key]);
    }
    return cloned;
  }

  // VULNÉRABLE: Lodash/jQuery si présent - DÉTECTÉ
  testLibraryPollution() {
    // Lodash vulnerable
    if (typeof _ !== 'undefined') {
      const malicious = JSON.parse('{"__proto__": {"polluted": true}}');
      _.merge({}, malicious);
      _.defaultsDeep({}, malicious);
    }
    
    // jQuery vulnerable
    if (typeof $ !== 'undefined') {
      const malicious = JSON.parse('{"__proto__": {"polluted": true}}');
      $.extend(true, {}, malicious);
    }
  }

  checkPollution() {
    const testObj: any = {};
    this.pollutionCheck = `
      Object vide - isAdmin: ${testObj.isAdmin}
      Object vide - polluted: ${testObj.polluted}
      Object vide - vulnerable: ${testObj.vulnerable}
    `;
  }
}