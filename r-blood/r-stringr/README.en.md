# r_stringr — real text operations (Blood 0.0.26)

Real `str` text functions under stringr operations, rebuilt after the
scalar version was rejected in cold review. Uses only verified Blood
std surface (`std.text.*`, `std.bytes.Bytes`): length in Unicode
scalars, count/detect/starts/ends, replace/remove all, trim/squish,
lower/upper, concat, dup, pad left/right with spaces (width in
chars), trunc/sub by char indices without breaking UTF-8, split to
`Vec<str>`, ASCII case-insensitive equality. No regex: patterns are
literal substrings, declared in each `///` comment.

Example: `r_stringr.str_count("banana", "na") == 2`.

License: original code MIT (see `LICENSE`). Upstream reference only:
stringr is MIT + file LICENSE (CRAN: https://cran.r-project.org/web/packages/stringr/index.html). No upstream code copied.

Status: cold-verified 2026-12-30 with Blood 0.0.26 by Muse 1: `blood test` green, real tests calling the functions with known values. Declared mechanical fixes on integration: house package.blood format, `let mut` to `let`, annotated u64 types and ownership clones where the compiler requires them; no semantic change.
