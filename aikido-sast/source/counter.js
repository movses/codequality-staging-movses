// Count values
class Counter extends Map {
  inc(key) {
    if (!this.has(key)) {
      this.set(key, 0);
    }
    this.set(key, this.get(key) + 1);
  }

  toJSON() {
    return Object.fromEntries(this);
  }
}

module.exports = Counter;
