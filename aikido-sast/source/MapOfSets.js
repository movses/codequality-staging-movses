class MapOfSets extends Map {
  add(key, value) {
    // add value to set at key
    if (!this.has(key)) {
      this.set(key, new Set());
    }

    this.get(key).add(value);
  }

  getUnion(keys) {
    // get union of sets from keys
    const union = new Set();
    keys.forEach((key) => {
      if (this.has(key)) {
        this.get(key).forEach((value) => {
          union.add(value);
        });
      }
    });

    return union;
  }

  toJSON() {
    return Object.fromEntries(this);
  }
}

module.exports = {
  MapOfSets,
};
