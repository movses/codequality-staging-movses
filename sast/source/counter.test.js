const Counter = require('./counter');

test('Counter', () => {
   const counter = new Counter();
   counter.inc('foo');
   expect(counter.toJSON()).toEqual({
       'foo': 1,
   })
});