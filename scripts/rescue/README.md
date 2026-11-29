# Rescue Scripts

The scripts that repaired the Astrofluenced Webflow export in March 2025. They're kept as a record of the rescue. They hard-code paths from the original machine, so they won't run as they are.

`start_local_server.py`, at the repo root, is the 28th script. It serves the site locally.

## Asset Recovery

  - `download_assets.sh` and `urls.txt`: download the 720 Webflow CDN assets the pages referenced
  - `extract_urls.py`: collect asset URLs from the pages
  - `replace_urls.py`: point those URLs, including `srcset` lists, at the local copies
  - `check_missing_assets.py`: find referenced assets that weren't downloaded, and fetch them from the CDN
  - `search_dropbox_images.py`: recover original filenames for broken Webflow images, find the originals, and update the homepage

## Paths and Links

  - `fix_external_links.py`: replace links to the live Webflow site with local ones
  - `fix_missing_html_extensions.py`: add `.html` to internal links, in pages and CSS
  - `fix_subdirectory_paths.py`: correct relative paths by folder depth
  - `fix_chart_analysis_links.py`: fix chart-analysis links and pagination, rename those files consistently, and build their index page

## Images

  - `fix_zodiac_images.py`, `fix_specific_zodiac_images.py`, `fix_corrupt_zodiac_images.py`, `replace_corrupt_images.py`: find, re-download, or replace missing and corrupted zodiac images
  - `add_zodiac_headers.py`, `fix_collection_header_images.py`: add zodiac header images to the sign collection pages
  - `fix_skeleton_images.py`: restore missing images on the about page
  - `fix_art_deco_images.py`: fix the Art Deco images on the timeline and main pages
  - `fix_cache_issues.py`: add cache-busting parameters so browsers reload fixed images

## CMS Content

A static export can't run Webflow's CMS, so these rebuilt what it used to fill in.

  - `fix_conditional_content.py`: make content that Webflow showed by condition visible
  - `fix_cms_content.py`: find and fill empty CMS elements
  - `fix_horoscope_collections.py`, `fix_targeted_horoscopes.py`, `fix_horoscope_visibility.py`: fill the empty horoscope collection pages and sections, and link them from the chart analyses
  - `fix_daily_chart_content.py`, `fix_chart_placeholders.py`: replace CMS placeholders with links to the chart analyses
  - `fix_artist_interpretations.py`, `fix_timeline_interpretations.py`: add the missing artist-interpretation images to the design-movement and timeline pages
  - `clean_empty_sections.py`: remove the empty placeholder sections that were left
