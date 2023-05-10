const { getSourceFile } = require('./SourceFile');

const SOURCE = `
function top(argument, unused) {
    console.log(argument);
    danger(argument, 1);
}
`;

test('extract_calls', () => {
  const file = getSourceFile('test.js', SOURCE, 'javascript');
  const dangerCall = file.extract_calls()[1];

  expect(dangerCall.function).toEqual('danger');
});

test('extractCallArguments', () => {
  const file = getSourceFile('test.js', SOURCE, 'javascript');
  const dangerCall = file.extract_calls()[1];

  expect(file.extractCallArguments(dangerCall.node)).toEqual(
    ['argument', '1'],
  );
});

test('findTopFunction', () => {
  const file = getSourceFile('test.js', SOURCE, 'javascript');
  const dangerCall = file.extract_calls()[1];

  const functionDeclaration = file.findTopFunction(dangerCall.node);

  expect(functionDeclaration.name).toEqual('top');
  expect(functionDeclaration.params).toEqual(['argument', 'unused']);
});
