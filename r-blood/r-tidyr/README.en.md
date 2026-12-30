# r_tidyr — real text/table operations (Blood 0.0.26)

Real `str`/`Vec<str>` functions under tidyr operations, rebuilt after
the scalar version was rejected in cold review. Uses only verified
Blood std surface (`std.text.split/join/split_once`,
`std.bytes.Bytes`): separate/unite, NA text (`""`/`"NA"`) replace,
drop and fill-down, uncount, expand grid of text pairs, nest/unnest,
hoist value after first separator, rectangling field lookup in
`k=v` pairs, complete with expected values, chop into joined groups,
pack. This is text-level tidying, not a data-frame library, declared
in each `///` comment.

Example: `r_tidyr.unite(parts, "-")` joins real strings.

License: original code MIT (see `LICENSE`). Upstream reference only:
tidyr is MIT (https://tidyr.tidyverse.org/LICENSE.html). No upstream code copied.

Status: cold-verified 2026-12-30 with Blood 0.0.26 by Muse 1: `blood test` green, real tests calling the functions with known values. Declared mechanical fixes on integration: house package.blood format, `let mut` to `let`, annotated u64 types and ownership clones where the compiler requires them; no semantic change.
