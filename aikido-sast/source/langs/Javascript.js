const nodePath = require('path');
// Javascript should be a subset of TypeScript
const TreeSitterTypescript = require('tree-sitter-typescript').typescript;
const { SourceFile } = require('../SourceFile');
const { Context } = require('../Context');
const log = require('../log');

function normaliseImportPath(path) {
  const parts = nodePath.parse(path);
  // remove any dots or slashes at the beginning of string
  const dir = parts.dir.replace(/^[./]*/, '');

  return `${dir}/${parts.name}`;
}

// Check if filePath can be importPath.
// Example, next are same pathes
// /src/controllers/user.js
// ../controlers/user
function isSameImportPath(filePath, importPath) {
  return normaliseImportPath(filePath).endsWith(normaliseImportPath(importPath));
}

class JavascriptFile extends SourceFile {
  importsCache = undefined;

  constructor(path, source) {
    super(path, source, TreeSitterTypescript);
  }

  extractFunctionName(node) {
    if (node.type === 'member_expression') {
      return {
        object: this.extractNodeText(node.objectNode),
        function: this.extractNodeText(node.propertyNode),
      };
    }

    return {
      object: undefined,
      function: this.extractNodeText(node),
    };
  }

  extractIdentifiers(node) {
    return this.query(`
    (
      [
        (identifier)
        (shorthand_property_identifier_pattern)
        (shorthand_property_identifier)
      ] @identifier
    )`).matches(node).map((match) => this.extractNodeText(match.captures[0].node));
  }

  extractImportsFromRequireCalls() {
    const matches = this.query(`
        (
          (call_expression
            function: (_) @function
            arguments: (_) @arguments
          ) @require_call
          (#eq? @function "require")
        )
      `).matches(this.tree.rootNode);

    return matches.map((match) => {
      const names = [];
      const functionNode = match.captures[0].node;
      if (functionNode.parent.type === 'variable_declarator') {
        // ... = require(...);
        names.push(...this.extractIdentifiers(functionNode.parent.nameNode));
      }

      const argumentNode = match.captures[2].node;
      const pathNode = argumentNode.namedChildren[0];
      return {
        node: match.captures[0].node,
        path: this.extractNodeText(pathNode).slice(1, -1),
        names,
      };
    });
  }

  extractImportsFromImportStatement() {
    const matches = this.query(`
        (import_statement) @import
      `).matches(this.tree.rootNode);

    return matches.map((match) => {
      const names = [];
      const importNode = match.captures[0].node;

      let path = 'UNDEFINED';
      const { sourceNode } = importNode;
      if (sourceNode) {
        path = sourceNode.text.slice(1, -1);
      } else {
        log.error('Cannot find source in import', importNode.text);
      }
      this.query(`
        (import_specifier
          name: (_) @name
          alias:  (_)? @alias
        ) @spec`).matches(importNode).forEach((match2) => {
        if (match2.captures[2]) {
          // we have alias
          names.push(match2.captures[2].node.text);
          return;
        }
        names.push(match2.captures[1].node.text);
      });

      return {
        node: match.captures[0].node,
        path,
        names,
      };
    });
  }

  extractImports() {
    // check if imporst cache undefined
    if (!this.importsCache) {
      const imports = this.extractImportsFromRequireCalls();
      this.importsCache = imports.concat(this.extractImportsFromImportStatement());
    }

    return this.importsCache;
  }

  extract_calls() {
    const matches = this.query(`
        (call_expression
          function: (_) @function
        ) @call
      `).matches(this.tree.rootNode);

    return matches.map((match) => ({
      node: match.captures[0].node,
      ...this.extractFunctionName(match.captures[1].node),
    }));
  }

  extractCallArguments(node) {
    const args = node.argumentsNode;
    if (!args.namedChildren) {
      return [];
    }

    return args.namedChildren;
  }

  // return imports that match specified path
  queryImports(path) {
    return this.extractImports().filter((importItem) => isSameImportPath(path, importItem.path));
  }

  // Check if source file imports include file with specified path.
  isImported(path, asName) {
    // check if current file and path we are looking are the same
    if (isSameImportPath(path, this.path)) {
      // If call as object we ignore same file imports
      // TODO: This is good heuristic. But flow is wrong
      // here we should check only import pathes (not call properties)
      if (asName) {
        return false;
      }

      return true;
    }

    return this.queryImports(path).some((imp) => {
      // if name is defined and matches import name
      if (asName) {
        const baseName = asName.split('.')[0];
        return imp.names.includes(baseName);
      }
      // name is undefined
      return true;
    });
  }

  /**
   * Finds the parent function of a given node by traversing up the AST.
   */
  findParentFunction(node) {
    let current = node;
    while (current) {
      if ((current.type === 'function_declaration') || (current.type === 'method_definition')) {
        const params = current.parametersNode;
        return {
          node: current,
          nameNode: current.nameNode,
          parametersNode: current.parametersNode,
          name: this.extractNodeText(current.nameNode),
          params: params.namedChildren.map((arg) => this.extractNodeText(arg)),
        };
      }

      if (current.type === 'arrow_function') {
        let parametersNode;
        const params = [];

        if (current.parametersNode) {
          // brackets (x) => {};
          parametersNode = current.parametersNode;
          params.push(...parametersNode.namedChildren.map((arg) => this.extractNodeText(arg)));
        } else {
          // no brackets x => {};
          parametersNode = current.parameterNode;
          params.push(this.extractNodeText(parametersNode));
        }

        if (current.parent.type === 'assignment_expression') {
          const left = current.parent.leftNode;

          let name = this.extractFunctionName(left).function;
          // special case for one function files `module.exports = () => {...}`
          // than function name is fileName
          if (name === 'exports') {
            name = nodePath.parse(this.path).name;
          }
          return {
            node: current,
            name,
            nameNode: left,
            parametersNode,
            params,
          };
        }
        if (current.parent.type === 'variable_declarator') {
          const left = current.parent.nameNode;

          const name = this.extractFunctionName(left).function;

          return {
            node: current,
            name,
            nameNode: left,
            parametersNode,
            params,
          };
        }
      }

      current = current.parent;
    }

    return undefined;
  }

  getContext(node) {
    const context = new Context();
    context.parentFunction = this.findParentFunction(node);

    if (!context.parentFunction) {
      // empty function - no context
      return context;
    }
    // set fiunction params in context
    context.parentFunction.params.forEach((param) => {
      context.setVariable(param, {
        sources: {
          params: [param],
        },
      });
    });

    // iterate over all statements inside function
    SourceFile.walk(context.parentFunction.node.bodyNode, node, (currentNode) => {
      if (currentNode.type === 'variable_declarator') {
        // const a = b;
        return;
      }
      switch (currentNode.type) {
        case '':
          break;
        default:
          break;
      }
    });
    // context.parentFunction.node

    return context;
  }

  // retunrn list of identifiers, that node depends
  // ex:
  //   fn(a) - first argument depends on indentifier a
  //   fn('abs') - second argument has no dependencies
  nodeDependencices(node) {
    return this.extractIdentifiers(node);
  }
}

module.exports = {
  JavascriptFile,
  isSameImportPath,
  normaliseImportPath,
};
