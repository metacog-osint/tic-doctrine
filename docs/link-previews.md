# Link previews, canonical links and sitemaps

Every program site carries the same head block, one preview image, a `robots.txt` and a `sitemap.xml`. A site that
shows link previews reads the served HTML and runs no scripts, so all of it is static.

`tools/link_preview.py` writes these files, and `tools/link_previews.json` holds the words for each site.

## What each page carries

- A title of about 60 characters that starts with the program's name and says what it measures.
- A description of about 160 characters, in whole sentences.
- A canonical link to the page's own address, and `lang="en"` on the page.
- `og:type`, `og:site_name`, `og:title`, `og:description`, `og:url`, `og:image` with its size and alternative text, and
  a `twitter:card` of `summary_large_image`.

The home page takes its title and description from `link_previews.json`. Every other page keeps its own. The 404 page
and any page marked `noindex` get no block and stay out of the sitemap.

## Adding a site

1. Add the site to `tools/link_previews.json`. `clean_urls` is true when the host serves `/method` for `method.html`,
   as Cloudflare Pages does. List a page under `no_address` when it shows something different for each query string,
   such as Orbit's object page: it gets the preview tags but no canonical link, and it stays out of the sitemap. Set
   `own_sitemap` when the site's build writes `sitemap.xml` itself.
2. Take a 1440-pixel-wide screenshot of the page and choose the region that shows the site's best view. Put the file
   name and the region (`[left, top, right, bottom]`) under `card`. Use the `side` layout for a map or a globe and the
   `wide` layout for a table or a chart. Name the data's owners in `credit` where their licence asks for it, and give
   the date of the picture in `dated`. Leave out any region that names victims or other private parties.
3. Draw the card into the site's source folder. This step needs Pillow and the IBM Plex fonts that each site serves:

   ```
   python tools/link_preview.py card <site> --shots <screenshots> --fonts <site>/fonts --out <source>/og-card.png
   ```

4. Write the head block, `robots.txt` and `sitemap.xml`, then check them:

   ```
   python tools/link_preview.py apply <site> <source>
   python tools/link_preview.py check <site> <source>
   ```

   Run `apply` again after a new page or a new card. A second run on an unchanged site changes nothing.
5. Make sure the site's build copies `og-card.png` as bytes. A build that reads every source file as text fails on it.
6. After the deploy, run `python tools/link_preview.py live <site>`. It reads the public site and every address in the
   sitemap.

## Sites that build their pages another way

Noisefloor's `tools/build_site.py` writes the same block, `robots.txt` and `sitemap.xml` from its page template. Vigil
and Context are single-page apps, so their builds write a page for each open section with that section's own title,
description and address (Vigil's `scripts/lib/sectionPages.mjs`, Context's `scripts/sectionPages.mjs`). Without that
step every section would name the home page as its address.
