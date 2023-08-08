const { filterLocation } = require('./files');

test('filterLocation filename', () => {
  expect(filterLocation({ excludeFiles: ['gulpfile'] }, 'src/gulpfile.babel.js')).toBe(false);
  expect(filterLocation({ excludeFiles: ['gulpfile'] }, 'src/otherfile.js')).toBe(true);

  expect(filterLocation({ excludeFiles: ['.test.'] }, 'some.test.js')).toBe(false);
});


test('filterLocation folders', () => {
  expect(filterLocation({ excludeFolders: ['node_modules'] }, 'node_modules/file.js')).toBe(false);
  expect(filterLocation({ excludeFolders: ['node_modules'] }, 'other/file.js')).toBe(true);
});
