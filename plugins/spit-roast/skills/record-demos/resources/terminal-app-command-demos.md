# Gated Resource: Merged Command & Terminal Demo Layout (Terminal Apps Only)

Load this resource **only** when documenting a **terminal / CLI application** (detected by CLI entrypoints, subcommand dispatch, or `man/man1/` pages). Non-CLI libraries and web apps should keep their standard layout.

## Layout principle

For terminal applications, **do not create a separate "Demos" page or sidebar section** disconnected from the command definitions. Merge them into a **single unified Command Reference page** where every demonstrated command renders as a responsive two-column row:

- **Left column (`minmax(0, 1.15fr)`):** Compact, dynamically-resizable `asciinema-player` (`fit: 'width'`) playing the command's `.cast` recording, with a static PNG poster fallback and optional fullscreen/expand control.
- **Right column (`minmax(0, 1fr)`):** Written command signature, sub-arguments, flags table, behavior description, and exit status.
- **Narrow viewports (`<= 900px`):** Stacks cleanly vertically with zero horizontal overflow.

## 1. Compact recording presets (`record-demos`)

Record command-scoped fixtures using compact terminal geometry so players fit gracefully in a half-width column without tiny unreadable fonts:

- **Standard inline command demo:** `--cols 72 --rows 14` (preferred for single commands and short subcommand walkthroughs).
- **Compact one-liner demo:** `--cols 64 --rows 10` (for terse output commands).
- Generate a matching PNG poster with `agg` (or static fallback) for `<noscript>` / README previews and store `.cast` + `.png` under `site/public/demos/<command>.{cast,png}`.

## 2. Responsive Starlight `<CommandDemo>` component (`build-docs`)

When scaffolding or upgrading a terminal app's Astro/Starlight site, add `site/src/components/CommandDemo.astro` using `asciinema-player` (`fit: 'width'` dynamically scales the terminal to fit the left pane width):

```astro
---
interface Props {
  id: string;
  castUrl: string;
  posterUrl?: string;
  alt: string;
  cols?: number;
  rows?: number;
}
const { id, castUrl, posterUrl, alt, cols = 72, rows = 14 } = Astro.props;
---

<section class="sr-command-demo" aria-label={alt}>
  <div class="sr-command-demo__media">
    <div
      class="sr-asciinema-mount"
      id={`demo-${id}`}
      data-cast={castUrl}
      data-cols={cols}
      data-rows={rows}
    ></div>
    {posterUrl && (
      <noscript>
        <img src={posterUrl} alt={alt} loading="lazy" />
      </noscript>
    )}
  </div>
  <div class="sr-command-demo__doc">
    <slot />
  </div>
</section>

<style>
  .sr-command-demo {
    display: grid;
    grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr);
    gap: 1.5rem;
    align-items: start;
    margin: 1.75rem 0;
  }
  .sr-command-demo__media {
    min-width: 0;
  }
  .sr-command-demo__doc {
    min-width: 0;
  }
  @media (max-width: 900px) {
    .sr-command-demo {
      grid-template-columns: 1fr;
    }
  }
</style>
```

Mount players on the client with `AsciinemaPlayer.create(el.dataset.cast, el, { fit: 'width', cols, rows, autoPlay: false, preload: true })` so the player dynamically resizes with the viewport and never overflows its column.

## 3. Unified Command Reference page pattern

```mdx
import CommandDemo from '../../components/CommandDemo.astro';

<CommandDemo
  id="palette"
  castUrl="/<repo>/demos/palette.cast"
  posterUrl="/<repo>/demos/palette.png"
  alt="Interactive live palette switcher preview"
>

### `mytool palette [list | switch | NAME]`

Switch color palettes interactively with live preview, list bundled themes, or select one directly.

- `list` — print available palettes with the active theme marked.
- `switch` — launch the interactive live switcher.
- `NAME` — persist a named palette immediately.

</CommandDemo>
```

## 4. Accessibility & verification checklist

- Provide a descriptive `alt` / `aria-label` and a concise written summary on the right column so screen-reader and text-only users get full command documentation without needing video playback.
- Verify both desktop (`>= 1280px`: side-by-side left demo / right description) and mobile (`<= 430px`: stacked with zero horizontal scrollbar).
