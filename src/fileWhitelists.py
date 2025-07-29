from pathlib import Path

# Extensions whitelisted for code quality analysis
EXTENSIONS_WHITE_LIST = [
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


def is_whitelisted_for_codequality(file_path):
    """Check if file is whitelisted for code quality analysis."""
    extension = Path(file_path).suffix[1:]
    return extension in EXTENSIONS_WHITE_LIST
