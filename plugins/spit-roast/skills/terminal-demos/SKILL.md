---
name: terminal-demos
description: Capture deterministic terminal demonstrations as self-hosted asciinema .cast recordings with PNG posters or stills, using GIFs only when a static preview truly needs one.
---

# Serve terminal demos

Use this skill when a terminal walkthrough would teach a repository's workflow better than more prose. A demo is a teaching asset, not a smoke alarm with a camera pointed at it.

## Make it reproducible

Use a small fixture repository or fixture data. Pin the working directory, locale, terminal dimensions, color settings, timestamps, temporary paths, and network behavior. Avoid credentials, personal paths, nondeterministic IDs, live network calls, and commands that mutate the user's real project. Keep the command sequence short and understandable.

Prefer an asciinema `.cast` file as the source asset. Include a PNG poster or still for README and link previews, and link to the `.cast` file from the documentation so users can replay the original terminal stream. Store assets in a documented, stable location and provide useful alt text and a transcript or summary for readers who cannot play recordings.

## Media policy

Do not make animated GIFs the default. Use a GIF only when a static README preview genuinely benefits from it and the source recording, poster, and size trade-off are recorded. A PNG still or poster plus the small `.cast` file is usually sharper, lighter, and easier to keep current.

Validate that the cast header and events are parseable, the poster matches the demonstrated state, the recording contains no secrets, and the referenced paths work from the built site. If asciinema or image capture is unavailable, fall back to a checked-in transcript and a static illustration or screenshot only with the user's approval. Report the fallback honestly.

