# Astrofluenced

A static archive of the 2023 Astrofluenced website, rescued from a Webflow export in 2025. It is live at [ai.august.style/generative-content/content-pipeline](https://ai.august.style/generative-content/content-pipeline).

## What It Was

  - Astrofluenced was astrology-based personal development content, written and illustrated by AI and run by one person.
  - Each week, about an hour of data entry in Notion fed Make.com scenarios. LLMs wrote the copy, Adobe Firefly made the art, and Make published to the Webflow CMS.
  - The homepage gives the weekly shape: 15 horoscope updates per sign, so 180 horoscopes a week, plus a 3-part personal development series, a weekly energy planner, and daily chart readings.
  - Sean designed the site in Webflow around hand-illustrated art, with Lottie line drawings that animate on scroll.

## What's Here

  + 142 HTML pages, frozen in October 2023
    - `learn-design-trends/`: 12 design-movement pages and 12 art-history visual timelines
    - `astrology-reading/`: horoscope collections, dated chart analyses, and planners
    - `about/` and the root pages
  - `assets/`: images, Lottie files, CSS, and JS, all local (about 110 MB)
  - `scripts/rescue/`: the repair scripts, explained by group in their own README
  - `scripts/hosting/`: fits the pages to their address on the portfolio
  - `start_local_server.py`: serves the site locally

## The Rescue

The Webflow export arrived broken. Links pointed at pages that didn't exist, images came through corrupted or missing, and asset paths went dead. Much of the original UX depended on CMS content and date-conditional visibility, which a static export can't run.

28 Python scripts repaired it in March 2025. 27 of them, now in `scripts/rescue/`, fixed paths and links, recovered and replaced images, and rebuilt what the CMS used to fill in. The 28th, `start_local_server.py`, serves the result.

This was one of three Webflow exports rescued the same way. Across the three, 55 Python scripts brought back 1,326 pages:

| Site                                 | Repo            | Scripts | Pages |
| ------------------------------------ | --------------- | ------- | ----- |
| 2023 portfolio                       | `webflow-2023`  | 16      | 75    |
| ArtMovementMuseum store and lookbook | `webflow-store` | 11      | 1,109 |
| Astrofluenced                        | `astrofluenced` | 28      | 142   |

A Framer CMS export from the same pipeline, `framer-cms-lookbook`, holds 499 pages and needed no scripts.

Some breakage remains. The shop page, most horoscope detail pages, and the timelines' narrative text never came back. They weren't in the export.

## Where It Serves

GitHub Pages serves this repo's pages at `seanivore.github.io/astrofluenced`, and the CDN serves a copy of its images from `cdn.august.style/media/sites/astrofluenced/`. The portfolio (`360-design`) proxies both by rewrite:

  - `/generative-content/content-pipeline`: the site, from `index.html`

`scripts/hosting/mount.py` fits the pages to that address, from `scripts/hosting/mount.json`. Run it after editing or adding a page; `--check` lists what it would change.

  - The front page links by absolute path, so it looks unstyled in a local preview. Every other page previews as usual.
  - Links the rescue left pointing at the wrong path are repaired when the file they meant is in the repo.
  - Each page's canonical link names its address on `ai.august.style`.

After adding an image, run `scripts/hosting/upload_media.sh`. GitHub Pages alone isn't enough for the images: about 1 cold request in 300 came back as a 503 (December 2026).

## Run It Locally

```bash
python3 start_local_server.py
```

It serves the repo root at `http://localhost:8000` and opens a browser. Locally, open pages by their `.html` names. GitHub Pages also serves them without the extension.

## Status

Archived. The site's content is as it was in 2023. A November 2026 cleanup removed Webflow placeholder text from the timelines and fixed the art-history pages' broken artwork paths.

## Site Recovery Status

This site is in deep recovery, pulled from the depths of the internet and clawed from the clenched jaws of Webflow. The static export has been transformed from a broken shell into a functioning archive through numerous rescue operations and script-based CPR. While not every corner has been fully resuscitated, the core experience has been salvaged and made navigable.

Many of the beautiful design elements and intricate details from the original site have been preserved, though some dynamic features that relied on Webflow's CMS remain in a simplified state. Consider this a functional archaeological exhibit - showing what once was while still being completely usable.