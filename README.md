# Pinpoint

Pinpoint turns plain-text files into slides on GNOME. Write a `.pin` deck
in the built-in editor or your own, rehearse with speaker notes and timings,
then present on a second display or export to PDF. Existing decks can keep
their images, video and transitions, including the original page curl.

## Get started

- Open the bundled introduction to see a deck or copy it into the editor.
- Start a new presentation to write slides with a live preview.
- Open the folder containing an existing deck so Pinpoint can find its media.

Save a UTF-8 text file as `talk.pin`. Separate slides with `---`.

```text
[font=Sans 48px]
[duration=20]

# Welcome

---
[bgcolor=#204060]

This is the second slide.
```

Use the arrow keys to change slides and **F11** to toggle fullscreen. See
the [presentation controls](docs/presenting.md), [format reference](docs/presentation-format.md)
and [command-line guide](docs/command-line.md).

## Build locally

Run `./scripts/local-flatpak.sh` to build and install the Rust app with the
GNOME 51 SDK. For the separate development app, add the `development`
argument. See [local Flatpak builds](docs/local-flatpak.md) and the
[development guide](docs/development.md).

## About

We built the [original Pinpoint](https://gitlab.gnome.org/Archive/pinpoint) at
Intel’s Open Source Technology Center in London to make it easier to create
good slides. I’ve kept using it ever since. This Rust version follows the
[C and GTK 4 rebuild](https://github.com/nedrichards/fun-pinpoint) and is
dedicated to the colleagues who made the original with me.

Pinpoint is licensed under the [LGPL 2.1 or later](COPYING). See the
[licensing notes](docs/licensing.md), [introduction media credits](data/introduction/ORIGIN.md)
and [documentation index](docs/README.md).
