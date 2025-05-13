from pathlib import Path


EXTENSIONS_BLACK_LIST = [
    "dll",
    "so",
    "dylib",
    "qm",
    "zip",
    "sql",
    "map",
    "eslintrc"
    "csproj",
    "gitkeep",
    "gitignore",
    "xls",
    "xlsx",
    "feature",
    "eot",
    "env",
    "inv",
    "svg",
    "css",
    "less",
    "md",
    "bru",
    "png",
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
    "png",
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
]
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
    "_ide_helper.php", """ huge file just intended for IDE autocomplete """
    "_spec.rb",
    ".test.ts",
    "gulpfile.js", """ local compilation tasks """
    "gulpfile.ts", """ local compilation tasks """
    "gulpfile.mjs", """ local compilation tasks """
    ".test.php",
    "_test.php",
    "/mock/",
    "/test/",
    "/e2etest/",
    "/tests/",
    "/Tests/",
    "__test__",
    "__tests__",
    "/unittests/",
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
    "/tests.py",
    "/lib/Doctrine/",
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
