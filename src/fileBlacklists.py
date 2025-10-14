from pathlib import Path

# Extensions blacklisted for static analysis
EXTENSIONS_BLACK_LIST = [
    "dll",
    "so",
    "dylib",
    "qm",
    "zip",
    "map",
    "eslintrc",
    "gitkeep",
    "gitignore",
    "xls",
    "xlsx",
    "xsb",
    "feature",
    "eot",
    "env",
    "inv",
    "svg",
    "css",
    "less",
    "md",
    "jar",
    "bru",
    "png",
    "jpg",
    "scss",
    "sh",
    "woff",
    "ttf",
    "woff2",
    "eot",
    "csv",
    "snap",
    "mat",
    "meta",
    "ttf",
    "pdf",
    "shader",
    "asset",
    "fbx",
    "prefab",
    "gif",
    "gz",
    "spriteatlas",
    "psd",
    "wav",
    "pyc",
    "webp",
    "bazel",
    "bzl",
    "md",
    "unity",
    "tgz",
    "asmdef",
    "exe",
]

# Additional extensions blacklisted specifically for AI-based reviews
AI_ADDITIONAL_EXTENSIONS_BLACK_LIST = [
    "lock",  # package-lock.json, yarn.lock, Gemfile.lock, etc.
    "sum",  # go.sum
    "mod",  # go.mod (when used as dependency manifest)
    "toml",  # Cargo.lock, pyproject.toml dependency sections
    "cfg",  # configuration files
    "ini",  # configuration files
    "conf",  # configuration files
    "config",  # configuration files
    "log",  # log files
    "tmp",  # temporary files
    "cache",  # cache files
    "backup",  # backup files
    "bak",  # backup files
    "orig",  # original files from merges
    "swp",  # vim swap files
    "swo",  # vim swap files
    "DS_Store",  # macOS system files
]
# File path patterns blacklisted for static analysis
CONTAINS_BLACK_LIST = [
    ".min.js",
    ".test.js",
    "/pdfjs/",
    "/lib/pdf.js",
    "jquery.js",
    "jquery-3.5.1.js",
    "jquery.dataTables.mjs",
    "fontawesome.js",
    "hogan_3.0.1.js",
    "angular-locale",
    "underscore.js",
    "underscore-1.13.1.js",
    "knockout-2.3.0.debug.js",
    "bootstrap.bundle.js",
    "bootstrap.esm.js",
    "bootstrap4.bundle.js",
    "bootstrap.js",
    "bootstrap-select.js",
    "knockout.debug.js",
    "bootstrap4.js",
    "bootstrap-colorpicker/serve.js",
    "fullcalendar.js",
    "moment-with-locales.js",
    "moment.js",
    "moment/locale",
    "MicrosoftAjax.js",
    "/MicrosoftAjax.debug.js",
    "MicrosoftMvcAjax.debug.js",
    "MicrosoftAjaxSerialization.js",
    ".spec.js",
    ".spec.ts",
    "_ide_helper.php",
    """ huge file just intended for IDE autocomplete """ "_spec.rb",
    ".test.ts",
    "gulpfile.js",
    """ local compilation tasks """ "gulpfile.ts",
    """ local compilation tasks """ "gulpfile.mjs",
    """ local compilation tasks """ ".test.php",
    "_test.php",
    "/mock/",
    "/test/",
    "/e2etest/",
    "/tests/",
    "/Tests/",
    "__test__",
    "__tests__",
    "/unittests/",
    "/UnityTest/",
    "_testing/",
    ".tests/",
    ".Tests/",
    ".test/",
    ".Test/",
    ".IntegrationTests/",
    ".IntegrationTest/",
    ".UnitTesting/",
    ".UnitTest/",
    "Third Party/",
    "/migrations/",
    "database_migrations/",
    "scripts/migration/",
    "Migrations.Python/",
    "/fixtures/",
    "/UnitTests/",
    "index.rst.txt",
    "_test.py",
    ".test.py",
    "/tests.py",
    "/lib/Doctrine/",
    "Tests.cs",
    "_test.go",
    "/smoketests/",
    "/__fixtures__/",
    "/__mocks__/",
    "ckeditor.js",
    "codemirror.js",
    "editor.worker.js",
    "/plugins/image/dialogs/image.js",
    "Test.cls",
    "test.cls"
]

# Additional file path patterns blacklisted specifically for AI-based reviews
AI_ADDITIONAL_CONTAINS_BLACK_LIST = [
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml",
    "Gemfile.lock",
    "Pipfile.lock",
    "poetry.lock",
    "composer.lock",
    "mix.lock",
    "rebar.lock",
    "stack.yaml.lock",
    "Cargo.lock",
    "go.sum",
    "/node_modules/",
    "/vendor/",
    "/deps/",
    "/.git/",
    "/.svn/",
    "/.hg/",
    "/build/",
    "/end2end/",
    "/e2e/",
    "/specs/",
    "/dist/",
    "/target/",
    "/bin/",
    "/obj/",
    "/.gradle/",
    "/.idea/",
    "/.vscode/",
    "/coverage/",
    "/.nyc_output/",
    "/logs/",
    "/tmp/",
    "/temp/",
    "/.cache/",
    "/webpack.config",
    "/rollup.config",
    "/vite.config",
    "/babel.config",
    "/jest.config",
    "/tsconfig.json",
    "/jsconfig.json",
    "/.eslintrc",
    "/.prettierrc",
    "/tslint.json",
    "/stylelint.config",
    "/.editorconfig",
    "/LICENSE",
    "/CHANGELOG",
    "/README",
    "/CONTRIBUTING",
    "/CODE_OF_CONDUCT",
    "/SECURITY",
    "/.gitattributes",
    "/.gitmodules",
    "/Makefile",
    "/CMakeLists.txt",
    "/autogen.sh",
    "/configure.ac",
    "/configure.in",
    "/Gruntfile",
    "/webpack-stats.json",
    "/manifest.json",
    "/service-worker.js",
    "/sw.js",
    "/doc/",
    "/docs/",
    "/examples/",
    "/samples/",
]


# Extensions whitelisted for code quality analysis
EXTENSIONS_SUPPORTED_CODE_QUALITY = [
    # JavaScript/TypeScript family
    "js",
    "jsx",
    "mjs",
    "cjs",
    "ts",
    "tsx",

    # Python
    "py",

    # Java
    "java",

    # C/C++
    "c",
    "cpp",
    "cc",
    "cxx",
    "h",
    "hpp",
    "hh",
    "hxx",
    "inl",

    # C#
    "cs",
    "csx",

    # Swift/Objective-C
    "swift",
    "m",
    "mm",

    # Ruby
    "rb",
    "erb",
    "rake",

    # PHP
    "php",

    # Frontend frameworks
    "vue",
    "svelte",
    "jsx",
    "tsx",
    "ng",
    "ngx",

    # Database
    "sql",
    "plsql",
    "tql",

    # R
    "r",
    "rmd",

    # Shell scripting
    "sh",
    "bash",
    "zsh",
    "bat",
    "cmd",

    # Perl
    "pl",
    "pm",
    "t",

    # Kotlin
    "kt",
    "kts",

    # Go
    "go",
    "mod",
    "sum",

    # Scala
    "scala",
    "sc",

    # Rust
    "rs",

    # Lua
    "lua",

    # Haskell
    "hs",
    "lhs",
    "cabal",

    # Groovy
    "groovy",
    "gvy",
    "gradle",

    # Dart
    "dart",

    # Julia
    "jl",

    # Elixir
    "ex",
    "exs",
    "heex",
    "leex",

    # Erlang
    "erl",
    "hrl",
    "escript",

    # Clojure
    "clj",
    "cljs",
    "cljc",
    "edn",

    # OCaml
    "ml",
    "mli",
    "mly",
    "mll",

    # Zig
    "zig"

]


def is_blacklisted_file(file_path):
    """Check if file is blacklisted."""
    extension = Path(file_path).suffix[1:]
    if extension in EXTENSIONS_BLACK_LIST:
        return True

    for black_list in CONTAINS_BLACK_LIST:
        if black_list in file_path:
            return True
        # also check file_path with starting slash (e.g. tests/ -> /tests/)
        if black_list in f"/{file_path}":
            return True

    return False


def is_blacklisted_for_codequality(file_path):
    """Check if file is blacklisted specifically for AI-based reviews."""
    # First check if the file extension is supported for code quality analysis
    extension = Path(file_path).suffix[1:]
    if extension not in EXTENSIONS_SUPPORTED_CODE_QUALITY:
        return True

    if extension in AI_ADDITIONAL_EXTENSIONS_BLACK_LIST:
        return True

    for black_list in AI_ADDITIONAL_CONTAINS_BLACK_LIST:
        if black_list in file_path:
            return True
        # also check file_path with starting slash (e.g. tests/ -> /tests/)
        if black_list in f"/{file_path}":
            return True

    return is_blacklisted_file(file_path)


def is_unused_by_checkov(file_path):
    """Check if file is blacklisted specifically for Checkov."""
    # https://github.com/bridgecrewio/checkov/blob/main/checkov/common/models/consts.py#L5
    CHECKOV_SUPPORTED_EXTENSIONS = ["tf", "yml", "yaml", "json", "template", "bicep", "hcl", "tfvars"]
    extension = Path(file_path).suffix[1:]
    if extension in CHECKOV_SUPPORTED_EXTENSIONS:
        return False

    lowercase_file_path = file_path.lower()
    if "docker" in lowercase_file_path:
        return False

    if file_path.endswith(".aikido"):
        return False

    return True
