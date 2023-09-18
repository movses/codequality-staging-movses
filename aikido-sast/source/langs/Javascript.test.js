const { JavascriptFile, normaliseImportPath } = require('./Javascript');

const SOURCE = `
function top(argument, unused) {
    console.log(argument);
    danger(argument, 1);
}
`;

test('extract_calls simple', () => {
  const file = new JavascriptFile('test.js', SOURCE);
  const dangerCall = file.extract_calls()[1];

  expect(dangerCall.function).toEqual('danger');
});

test('extract_calls multiline', () => {
  const MULTILINE_CALL = `
    danger({
      argument: 1
    }, 1);
    `;

  const file = new JavascriptFile('test.js', MULTILINE_CALL);
  const dangerCall = file.extract_calls()[0];

  expect(dangerCall.node.text).toEqual(`danger({
      argument: 1
    }, 1)`);
});

test('extract_calls object', () => {
  const file = new JavascriptFile('test.js', SOURCE);
  const consoleCall = file.extract_calls()[0];

  expect(consoleCall.object).toEqual('console');
  expect(consoleCall.function).toEqual('log');
});

test('extractCallArguments', () => {
  const file = new JavascriptFile('test.js', SOURCE);
  const dangerCall = file.extract_calls()[1];

  const args = file.extractCallArguments(dangerCall.node);

  expect(args[0].text).toEqual('argument');
  expect(args[1].text).toEqual('1');
});

test('nodeDependencices', () => {
  const SHORT_HAND_CALL = `
  danger({
    argument: arg1,
    arg2
  }, 1);
  `;
  const file = new JavascriptFile('test.js', SHORT_HAND_CALL);
  const dangerCall = file.extract_calls()[0];

  const args = file.extractCallArguments(dangerCall.node);
  const firstArgDependencies = file.nodeDependencices(args[0]);

  expect(firstArgDependencies).toEqual(['arg1', 'arg2']);
});

describe('Find parent function', () => {
  test('Named function', () => {
    const NAMED_FUNCTION = `
      function top(argument, unused) {
          console.log(argument);
          danger(argument, 1);
      }
    `;

    const file = new JavascriptFile('test.js', NAMED_FUNCTION);
    const dangerCall = file.extract_calls()[1];

    const functionDeclaration = file.findParentFunction(dangerCall.node);

    expect(functionDeclaration.name).toEqual('top');
    expect(functionDeclaration.nameNode.text).toEqual('top');
    expect(functionDeclaration.params).toEqual(['argument', 'unused']);
  });

  test('Exported arrow function', () => {
    const ARROW_FUNCTION = `
    exports.func = async (arg) => {
      console.log(arg);
    };
    `;

    const file = new JavascriptFile('test.js', ARROW_FUNCTION);
    const consoleCall = file.extract_calls()[0];

    const functionDeclaration = file.findParentFunction(consoleCall.node);

    expect(functionDeclaration.name).toEqual('func');
    expect(functionDeclaration.nameNode.text).toEqual('exports.func');
    expect(functionDeclaration.params).toEqual(['arg']);
  });

  test('Arrow function variable', () => {
    const CLASS_METHOD = `
    const func = (arg) => {
      console.log(arg);
    };
    `;

    const file = new JavascriptFile('single.js', CLASS_METHOD);
    const consoleCall = file.extract_calls()[0];

    const functionDeclaration = file.findParentFunction(consoleCall.node);

    expect(functionDeclaration.name).toEqual('func');
    expect(functionDeclaration.params).toEqual(['arg']);
  });

  test('Arrow function without brackets', () => {
    const CODE = `
    const func = x => {
      console.log(x);
    };
    `;

    const file = new JavascriptFile('single.js', CODE);
    const consoleCall = file.extract_calls()[0];

    const functionDeclaration = file.findParentFunction(consoleCall.node);

    expect(functionDeclaration.name).toEqual('func');
    expect(functionDeclaration.params).toEqual(['x']);
  });

  test('Arrow function as default export', () => {
    const ARROW_FUNCTION = `
    module.exports = async (arg) => {
      console.log(arg);
    };
    `;

    const file = new JavascriptFile('single.js', ARROW_FUNCTION);
    const consoleCall = file.extract_calls()[0];

    const functionDeclaration = file.findParentFunction(consoleCall.node);

    expect(functionDeclaration.name).toEqual('single');
    expect(functionDeclaration.nameNode.text).toEqual('module.exports');
    expect(functionDeclaration.params).toEqual(['arg']);
  });

  test('Class method', () => {
    const CLASS_METHOD = `
    class Database {
      create(arg) {
        console.log(arg);
      }
    };
    `;

    const file = new JavascriptFile('single.js', CLASS_METHOD);
    const consoleCall = file.extract_calls()[0];

    const functionDeclaration = file.findParentFunction(consoleCall.node);

    expect(functionDeclaration.name).toEqual('create');
    expect(functionDeclaration.nameNode.text).toEqual('create');
    expect(functionDeclaration.params).toEqual(['arg']);
  });
});

const SOURCE_IMPORTS = `
const lib = require("../lib");
`;

test('Extract imports require function', () => {
  const file = new JavascriptFile('test.js', SOURCE_IMPORTS);
  const imports = file.extractImports();

  expect(imports[0].path).toEqual('../lib');
  expect(imports[0].names).toEqual(['lib']);
});

const SOURCE_IMPORTS_OBJECT = `
const { name1, name2 } = require("../lib");
`;

test('Extract imports require function (object)', () => {
  const file = new JavascriptFile('test.js', SOURCE_IMPORTS_OBJECT);
  const imports = file.extractImports();

  expect(imports[0].path).toEqual('../lib');
  expect(imports[0].names).toEqual(['name1', 'name2']);
});

test('Extract imports from import statement', () => {
  const SOURCE_IMPORTS_STATEMENT = `
    import { name1 as alias, name2 } from "../lib";
  `;
  const file = new JavascriptFile('test.js', SOURCE_IMPORTS_STATEMENT);
  const imports = file.extractImports();

  expect(imports[0].path).toEqual('../lib');
  expect(imports[0].names).toEqual(['alias', 'name2']);
});

describe('isImported', () => {
  test('normalise path', () => {
    expect(normaliseImportPath('../controllers/users.js')).toEqual('controllers/users');
  });

  test('Same file', () => {
    const IMPORT_SOURCE = 'const lib = require(\'../repositories/users\');';
    const file = new JavascriptFile('controllers/users.js', IMPORT_SOURCE);

    expect(file.isImported('src/controllers/users.js')).toEqual(true);
  });

  test('Pathes match function', () => {
    const IMPORT_SOURCE = 'const lib = require(\'../controllers/users\');';
    const file = new JavascriptFile('test.js', IMPORT_SOURCE);

    expect(file.isImported('src/controllers/users.js')).toEqual(true);
    expect(file.isImported('src/controllers/company.js')).toEqual(false);
    expect(file.isImported('src/repositories/users.js')).toEqual(false);
  });

  test('Object match function', () => {
    const IMPORT_SOURCE = 'const users = require(\'../controllers/users\');';
    const file = new JavascriptFile('test.js', IMPORT_SOURCE);

    expect(file.isImported('src/controllers/users.js', 'users')).toEqual(true);
    expect(file.isImported('src/controllers/users.js', 'companies')).toEqual(false);
  });
});

const SOURCE2 = `
function top(argument, unused) {
    const str = 'simple string';
    const params {
      param1: argument,
    };
    danger(str, params, unknown);
}
`;

test('get Context', () => {
  const file = new JavascriptFile('test.js', SOURCE2);
  const dangerCall = file.extract_calls()[0];

  const context = file.getContext(dangerCall.node);

  // functions params
  expect(context.variables.get('argument').sources.params).toEqual(['argument']);
  // expect(functionDeclaration.params).toEqual(['argument', 'unused']);
});
