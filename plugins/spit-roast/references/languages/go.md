---
id: go
display_name: Go
languages: [go]
tier: 1
manifests: [go.mod, go.sum, go.work]
extensions: [.go]
shebangs: []
doc_formats: [godoc]
default_doc_format: godoc
doc_generators: [go-doc, pkgsite]
---

# Go Profile

## Discovery signals

- Primary manifests: `go.mod`, `go.work`, `go.sum`.
- Source roots: module root, `pkg/`, `cmd/`, `internal/` (report `internal/` separately as non-exported to external callers).
- Existing doc markers: `doc.go` package comments, `// Package <name> ...` headers, and exported identifier comments (`// SymbolName ...`).

## Default exclusions

- `vendor/`, `testdata/`, generated files carrying `// Code generated ... DO NOT EDIT.` headers (`*_pb.go`, `*_gen.go`, `mock_*.go`), and `.git/`.
- Exclude `internal/` and `*_test.go` from docstring edits unless explicitly opted in.

## Public surface

- Package comments (`doc.go` or primary package file) and exported (capitalized) types, interfaces, functions, methods, constants, and variables in non-`internal/` packages.
- For CLI repositories under `cmd/`, focus on package-level purpose and exported command entrypoints.

## Confirmation questions

- Which Go modules or packages are in scope (and should `internal/` or `cmd/` be included)?
- Should every exported symbol comment strictly begin with the exported identifier name (`// FuncName ...`) per standard Go doc convention?
- Should runnable `Example*` test functions be preserved only, or added in separate `example_test.go` files?

## Docstring idioms

- Place `//` comments immediately above package declarations and exported symbols with no blank line in between.
- Start exported symbol comments with the symbol name (`// ParseConfig reads ...`) and package comments with `// Package <name> ...`.
- Document nil handling, returned errors, context cancellation, concurrency safety, and side effects only when evidenced by code or tests.
- Preserve build tags (`//go:build`), `//go:generate`, and linter directives (`//nolint:...`) intact.

## Validation and docs bridge

- Repository checks when available: `gofmt -l .`, `go vet ./...`, `go test ./...`, `go doc <pkg>`.
- Docs bridge: `go doc` / `pkgsite` (or `gomarkdoc` if already configured) provides API reference; link from Astro/Starlight reference navigation rather than duplicating full signatures manually.
