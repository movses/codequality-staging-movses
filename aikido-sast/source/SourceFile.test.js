const TreeSitterJavascript = require('tree-sitter-javascript');
const { SourceFile } = require('./SourceFile');

// jest test for extractSnippetFromLines
describe('Extract snippet from lines', () => {
  const sourceText = `zero
one
two
three
four`;

  const sourceFile = new SourceFile('some.js', sourceText, TreeSitterJavascript);

  it('ignores duplicate lines and negative values', () => {
    expect(sourceFile.extractSnippetFromLines([-1, 1, 1, 2])).toBe('one\ntwo\n');
  });

  it('add comments on lines that removed', () => {
    expect(sourceFile.extractSnippetFromLines([1, 4])).toBe(`one
// Lines 3...4 removed from snippet
four\n`);
  });

  it('if only one line removed keep it', () => {
    expect(sourceFile.extractSnippetFromLines([1, 3])).toBe(`one
two
three\n`);
  });
});
