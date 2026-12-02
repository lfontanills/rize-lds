---
title: Image Quality
section: §5 Accessibility
subsection: []
owner: engineering
status: Stable
classification: Platform Requirement
applies_to:
- Pathways
- Pillars
- MBA
cross_cuts: []
applies_to_objects:
- every-page
pipeline_links: []
notion_url: https://app.notion.com/p/3720538d03838027b639d4e35ae64837
notion_last_edited: '2026-06-01T21:09:16.345Z'
---

# Standard

> Images are sized appropriately for the rendering context. Minimum width for images displayed in the content area is 558 pixels. Images are saved in `.png` or `.jpg` format.

## Why

Images that render too small at standard zoom levels are inaccessible to students with low vision, even when alt text is present. Low-resolution images that pixelate at higher zoom levels create the same problem. The 558-pixel minimum is the resolution threshold the platform's content area requires for readable display across devices and zoom levels.

## What compliance looks like

- **Required.** Informational images are at least 558 pixels wide at their largest dimension. {auto}
- **Required.** Image format is `.png` (for diagrams, screenshots, and graphics with sharp edges) or `.jpg` (for photographs). {auto}

## Recommended

- Images embedded at sizes much larger than necessary (a 4000-pixel image rendered at 600 pixels) waste bandwidth without accessibility benefit. Size to the rendering context.

## Cross-cuts

- None

## See also

- §3 (all resource pages with images), Formatting & Style hub.

---

# Open Item(s)

None
