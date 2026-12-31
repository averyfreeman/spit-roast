---
name: record-demos
description: Capture deterministic terminal demonstrations as self-hosted asciinema .cast recordings with PNG posters or stills, using GIFs only when a static preview truly needs one.
---

# Record demos

Use this skill when a terminal walkthrough teaches a repository's workflow better than prose alone.

## Make it reproducible

Use a small fixture repository or fixture data. Pin the working directory, locale, terminal dimensions, color settings, timestamps, temporary paths, and network behavior. Avoid credentials, personal paths, nondeterministic IDs, live network calls, and commands that mutate the user's real project. Keep the command sequence short and clear.

Prefer an asciinema `.cast` file as the source asset. Include a PNG poster or still for README and link previews, and link to the `.cast` file from documentation so readers can replay the terminal stream. Store assets in a documented, stable location with descriptive alt text and a short transcript or summary for readers who cannot play recordings.

## Media policy

Do not make animated GIFs the default. Use a GIF only when a static README preview genuinely benefits from it and the source recording, poster, and size trade-off are recorded.

Validate that the `.cast` header and events parse cleanly, the poster matches the demonstrated state, no secrets appear in the output, and referenced paths work from the built site. If `asciinema` or image capture is unavailable, fall back to a checked-in transcript and static illustration only with user approval, and report the fallback honestly.
