const { PhpFile } = require('./Php');

describe('extract_calls', () => {
  test('scoped call simple', () => {
    const SOURCE = `<?php

        class User extends Model
        {
            protected static function booted()
            {
                static::addGlobalScope(new AncientScope);
            }
        }
    `;
    const file = new PhpFile('test.php', SOURCE);
    const call = file.extract_calls()[0];

    expect(call.function).toEqual('addGlobalScope');
  });

  test('member call simple', () => {
    const SOURCE = `<?php

        class User extends Model
        {
            protected static function booted()
            {
                $this->someMembrer->addGlobalScope(new AncientScope);
            }
        }
    `;
    const file = new PhpFile('test.php', SOURCE);
    const call = file.extract_calls()[0];

    expect(call.function).toEqual('addGlobalScope');
  });
});

describe('Extract imports (use)', () => {
  test('use with alias', () => {
    const SOURCE = `<?php
    use My1\\Full\\Classname as Another;
    use My2\\Full\\Classname;
    `;

    const file = new PhpFile('test.php', SOURCE);
    const imports = file.extractImports();

    expect(imports[0].path).toEqual('My1\\Full\\Classname');
    expect(imports[1].path).toEqual('My2\\Full\\Classname');
  });
});
