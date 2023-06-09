const getSourceFile = require('./langs/getSourceFile');
const { getTrace, buildTraces, forEachPath } = require('./trace');

test('getTrace return correct id', () => {
  const SOURCE = `
  function parent(argument) {
    target(argument);
  }`;
  const sourceFile = getSourceFile('file1.js', SOURCE, 'javascript');
  const targetNode = sourceFile.extract_calls()[0].node;

  const trace = getTrace(sourceFile, targetNode);
  expect(trace.id).toEqual('file1.js::parent');
});
