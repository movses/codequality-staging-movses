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
    "safetensors",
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
    "jar",
    "bru",
    "png",
    "jpg",
    "scss",
    "woff",
    "ttf",
    "woff2",
    "eot",
    "csv",
    "snap",
    "mat",
    "meta",
    "overrideController",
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
    "unity",
    "tgz",
    "asmdef",
    "exe",
    "bnk",
    "pyi",
]

# File path patterns blacklisted for static analysis
CONTAINS_BLACK_LIST = [
    ".min.js",
    ".test.js",
    "/pdfjs/",
    "/lib/pdf.js",
    "jquery.js",
    "grid.jqueryui.js",
    "jquery-3.5.1.js",
    "jquery.dataTables.mjs",
    ".pnp.loader.mjs",
    "fontawesome.js",
    "hogan_3.0.1.js",
    "angular-locale",
    "underscore.js",
    "underscore-1.13.1.js",
    "knockout-2.3.0.debug.js",
    "knockout-2.1.0.debug.js",
    "knockout-2.2.0.debug.js",
    "knockout-2.2.1.debug.js",
    "knockout-3.5.1.debug.js",
    "knockout-2.2.1.js",
    "knockout-2.3.0.js",
    "knockout-2.1.0.js",
    "knockout-2.2.0.js",
    "knockout-3.5.1.js",
    "/dbnetgrid_lite.js",
    "/dbnetsearch.js",
    "/MicrosoftMvcAjax.js",
    "/dbnetedit.js",
    "/dbnetgrid.js",
    "/overlib_csstyle_mini.js",
    "/overlib_cssstyle.js",
    "/overlib.js",
    "/overlib_anchor_mini.js",
    "log4javascript_production.js",
    "/overlib_shadow.js",
    "/APS.Web.UI.Knockout.js",
    "/APS.Web.UI.Namespaces.js",
    "/require.js",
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
    ".spec.json",
    ".spec.ts",
    "-spec.ts",
    "_ide_helper.php",  # huge file just intended for IDE autocomplete,
    "_spec.rb",
    ".test.ts",
    "gulpfile.js",  # local compilation tasks
    "gulpfile.ts",  # local compilation tasks
    "gulpfile.mjs",  # local compilation tasks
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
    "/UnityTest/",
    "_testing/",
    ".tests/",
    ".Tests/",
    "_mock.go",
    ".test/",
    ".Test/",
    ".IntegrationTests/",
    ".IntegrationTest/",
    ".UnitTesting/",
    ".UnitTest/",
    "Third Party/",
    "/migrations/",
    "/Migrations/",
    "/migration.sql",
    "database_migrations/",
    "scripts/migration/",
    "Migrations.Python/",
    "/fixtures/",
    "/UnitTests/",
    "index.rst.txt",
    "_test.py",
    ".test.py",
    ".story.exs",
    "/tests.py",
    "/lib/Doctrine/",
    "Tests.cs",
    ".Designer.cs",
    "_test.go",
    ".capnp.go",
    "_test.rs",
    "/smoketests/",
    "/__fixtures__/",
    "/__mocks__/",
    "/mocks/",
    "/wire-mock/",
    "ckeditor.js",
    "codemirror.js",
    "editor.worker.js",
    "/plugins/image/dialogs/image.js",
    "Test.cls",
    "test.cls",
    "/integrationTest/",
    "/integrationtest/",
    "/integration-test/",
    "/integration_test/",
    "/integrationTests/",
    "/integrationtests/",
    "/integration-tests/",
    "/integration_tests/",
    "/jest-transform-cache-",
    "/mxEditor.js",
    "/mxUtils.js",
    "/system.src.js",
    "/system-csp-production.src.js",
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

    if 'locale/' in file_path and file_path.endswith('.json'):
        return True
    
    if 'locales/' in file_path and file_path.endswith('.json'):
        return True
    
    if 'i18n/' in file_path and file_path.endswith('.json'):
        return True
    
    if 'internationalization/' in file_path and file_path.endswith('.json'):
        return True

    return False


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
