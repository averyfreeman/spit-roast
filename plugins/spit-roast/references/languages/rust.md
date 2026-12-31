---
id: rust
display_name: Rust
languages: [rust]
tier: 1
manifests: [Cargo.toml, Cargo.lock, rust-toolchain.toml, rust-toolchain]
extensions: [.rs]
shebangs: []
doc_formats: [rustdoc]
default_doc_format: rustdoc
doc_generators: [cargo-doc, rustdoc]
---

# Rust Profile

## Discovery signals

- Primary manifests: `Cargo.toml` (package or `[workspace]`), `Cargo.lock`, `rust-toolchain.toml`.
- Source roots: `src/`, workspace member crates under `crates/` or workspace `members` paths, `lib.rs`, `main.rs`, `mod.rs`.
- Existing doc markers: `///` outer item doc comments, `//!` inner module or crate doc comments, `#![warn(missing_docs)]` or `#![deny(missing_docs)]`.

## Default exclusions

- `target/`, `vendor/`, generated `OUT_DIR` artifacts, generated protobuf/bindgen/build-script outputs, and `.git/`.
- Exclude `build.rs`, `benches/`, `examples/`, and `tests/` from docstring edits unless explicitly opted in.

## Public surface

- Crate roots (`src/lib.rs`, workspace library crates), `pub` modules, structs, enums, traits, type aliases, functions, methods, constants, and `pub use` re-exports.
- Treat `pub(crate)` and private items as internal unless the user explicitly includes internal APIs.

## Confirmation questions

- Which workspace crates or modules are in scope?
- Should `pub(crate)` helpers, binaries (`src/main.rs`), examples, or tests be included?
- Should runnable doctests be added, or prose-only examples (`no_run` / `ignore`) where fixtures are unavailable?

## Docstring idioms

- Use `///` for items and `//!` for modules and crate roots.
- Start with a concise single-line summary sentence.
- Preserve existing intra-doc links (`[TypeName]`, `[module::item]`), attributes, and working doctests.
- Add `# Errors`, `# Panics`, `# Safety`, `# Examples`, or feature-gate notes only when supported by the implementation or tests.
- Never claim thread safety, lock-freedom, or invariants that are not evidenced in code.

## Validation and docs bridge

- Repository checks when available: `cargo fmt --check`, `cargo check`, `cargo test`, `cargo test --doc`, `cargo doc --no-deps`.
- Docs bridge: `cargo doc --no-deps` produces RustDoc HTML; link to RustDoc output or host alongside Astro/Starlight reference navigation without duplicating generated API pages by hand.
