---
status: accepted
---

# Detect language profiles, then require confirmation before source writes

Repositories can contain multiple languages, generated code, vendor trees, and misleading build artifacts. Automatic detection is useful for discovery but should not silently decide which source files are edited. We decided: Run a read-only evidence pass over manifests, extensions, build files, repository structure, and generated/vendor markers. Report candidates, roots, evidence, confidence, and exclusions. Start with Rust and Go profiles, then ask the user to confirm or override the selected profiles before any docstring mutation. The reason is: This combines the convenience of detection with an explicit safety boundary. Unsupported or low-confidence repositories can still receive a useful report without receiving speculative edits.
