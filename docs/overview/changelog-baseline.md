---
title: "Release Baseline"
description: "Source-derived Release Baseline documentation for developers maintaining, extending, packaging, or contributing to ASCII VJ Remix."
nav_order: 3
parent: "Overview"
---

# Release Baseline

The current release is **1.4.0**. The [Changelog](/docs/reference/changelog/) contains the full version history.

[Download v1.4.0](https://github.com/aindaco1/ascii-vj-remix/releases/tag/v1.4.0).

See the [Feature Set](/docs/overview/features/) for current controls and the upstream [release records](https://github.com/aindaco1/ascii-vj-remix/blob/bb2ffed1e84cc57ad78e30550c0129f155f5e1ef/docs/releases/README.md) for version-specific validation and platform coverage.



## 1.4.0 Release Notes

- Turn on **3D touch** under Space / Motion. Orbit, pan and zoom a grid of
  brightness-driven columns or floating tiles. Trigger Hole, Bump, Repel,
  Ripple, Blast and Melt in the preview or from the keyboard.
- **Copy as ASCII text** copies one glyph frame with Unicode, spaces and line
  breaks. If clipboard access fails, copy the selected text in the dialog.
- Paste a YouTube video, playlist
  or channel link into **Source → YouTube**. Play a local copy while Remix
  prepares the next clip. A moving bar indicates loading. The queue starts
  with sound enabled and remembers mute for the session. If the browser
  lacks an MP4 codec, bundled FFmpeg decodes the picture and sound.
- Review the added helper notices under **Software licenses**.
- Pause and resume videos from **Source**, with mute and volume controls.
  Pop Out fits the full frame when video and display proportions differ.
- On Windows, Pop Out can show media while the GPU prepares procedural
  scenes in the background.
- Finish the last buffered frames of FFmpeg clips before stopping or looping.
  Target FPS changes keep the media clock running at the same speed.
- Keep adaptive Stream packets in order and discard work from old sessions.
  Stream remains a development feature.

See the [1.4.0 release record](https://github.com/aindaco1/ascii-vj-remix/blob/bb2ffed1e84cc57ad78e30550c0129f155f5e1ef/docs/releases/RELEASE_1.4.0.md).



## Source Material

This page is generated from ASCII VJ Remix source material. Primary sources:
- [CHANGELOG.md](https://github.com/aindaco1/ascii-vj-remix/blob/bb2ffed1e84cc57ad78e30550c0129f155f5e1ef/CHANGELOG.md)
