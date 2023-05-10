/* eslint-disable max-classes-per-file */

const Parser = require('tree-sitter');

const TreeSitterJavascript = require('tree-sitter-javascript');
const TreeSitterPhp = require('tree-sitter-php');
const TreeSitterPython = require('tree-sitter-python');

const SNIPPET_SIZE = 2;

class SourceFile {
  path;

  source;

  tree;

  language;

  parser;

  extractNodeText(node) {
    // extract node text
    const text = this.source.slice(node.startIndex, node.endIndex);

    return text.replace(/\s/g, '');
  }

  extractSnippet(node, size = SNIPPET_SIZE) {
    const lines = this.source.split(/\r?\n/);
    const startRow = node.startPosition.row - size;
    const endRow = node.startPosition.row + size + 1;

    return lines.slice(Math.max(0, startRow), endRow).join('\n');
  }

  query(query) {
    return new Parser.Query(this.language, query);
  }

  constructor(path, source, language) {
    this.path = path;
    this.source = source;

    this.parser = new Parser();
    this.language = language;
    this.parser.setLanguage(this.language);
    this.tree = this.parser.parse(this.source);
  }
}

class JavascriptFile extends SourceFile {
  constructor(path, source) {
    super(path, source, TreeSitterJavascript);
  }

  extract_calls() {
    const matches = this.query(`
      (call_expression
        function: (_) @function
      ) @call
    `).matches(this.tree.rootNode);

    return matches.map((match) => ({
      function: this.extractNodeText(match.captures[1].node),
      node: match.captures[0].node,
    }));
  }

  extractCallArguments(node) {
    const args = node.argumentsNode;

    return args.namedChildren.map((arg) => this.extractNodeText(arg));
  }

  findTopFunction(node) {
    let current = node;
    while (current) {
      if (current.type === 'function_declaration') {
        const params = current.parametersNode;
        return {
          node: current,
          name: this.extractNodeText(current.nameNode),
          params: params.namedChildren.map((arg) => this.extractNodeText(arg)),
        };
      }
      current = current.parent;
    }

    return undefined;
  }
}

class PhpFile extends SourceFile {
  constructor(path, source) {
    super(path, source, TreeSitterPhp);
  }

  extract_calls() {
    const matches = this.query(`
      (function_call_expression
        function: (_) @function
      ) @call
    `).matches(this.tree.rootNode);

    return matches.map((match) => ({
      function: this.extractNodeText(match.captures[1].node),
      node: match.captures[0].node,
    }));
  }
}

class PythonFile extends SourceFile {
  constructor(path, source) {
    super(path, source, TreeSitterPython);
  }

  extract_calls() {
    const matches = this.query(`
      (call
        function: (_) @function
      ) @call
    `).matches(this.tree.rootNode);

    return matches.map((match) => ({
      function: this.extractNodeText(match.captures[1].node),
      node: match.captures[0].node,
    }));
  }
}

function getSourceFile(path, source, languageName) {
  if (languageName === 'javascript') {
    return new JavascriptFile(path, source);
  }

  if (languageName === 'php') {
    return new PhpFile(path, source);
  }

  if (languageName === 'python') {
    return new PythonFile(path, source);
  }

  throw new Error(`Unknown language: ${languageName}`);
}

module.exports = {
  SourceFile,
  getSourceFile,
};
