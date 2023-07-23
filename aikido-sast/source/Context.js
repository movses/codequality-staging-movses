// keep execution context for
class Context {
  parentFunction;

  variables;

  constructor() {
    this.variables = new Map();
  }

  setVariable(name, variable) {
    this.variables.set(name, variable);
  }
}

module.exports = {
  Context,
};
