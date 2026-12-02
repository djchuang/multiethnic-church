# multiethnic.church

Static version of the former WordPress site at https://multiethnic.church, built with
[Astro](https://astro.build) and the [Alkaline](https://github.com/AMagicianNamedGob/alkaline) theme (MIT, see `LICENSE-alkaline-theme`),
hosted on GitHub Pages.

## Where things are

| What | Where |
| --- | --- |
| Posts (articles) | `src/data/blog/*.md` |
| Pages (About, Books, Events, Contact, …) | `src/data/pages/*.md` — `index.md` is the home page |
| Resources page (old Link Library) | `src/data/wp/resources.json`, rendered by `src/pages/resources.astro` |
| Site title, nav menu, author | `src/alkaline.config.ts` |
| Images | `public/wp-content/uploads/…` (same paths as WordPress) |
| Old attachment-page URLs → image files | `src/data/wp/attachment-redirects.json` |

Each post/page has a `permalink` in its frontmatter. That is its URL, the same one it had on
WordPress, so old links keep working. To add a post, copy an existing file in
`src/data/blog/`, change the frontmatter, and write the body in Markdown or HTML.

Kept WordPress URLs: `/post-slug/`, `/page-slug/`, `/blog/`, `/blog/page/N/`,
`/category/NAME/` (+ `/page/N/`), `/tag/NAME/` (+ `/page/N/`), attachment pages,
and `/feed/` (redirects to `/rss.xml`).

## Run locally

```sh
npm install
npm run dev      # http://localhost:4321
npm run build    # output in dist/
```

## Deploying

Every push to `main` runs `.github/workflows/deploy.yml`, which builds the site and
publishes it to GitHub Pages. On its first run it also copies the images listed in
`wp-uploads.txt` from the old WordPress server into `public/wp-content/uploads/` and
commits them — so let that run succeed **before** pointing the domain at GitHub.

`scripts/convert-wordpress.py` is the one-time converter used to turn the WordPress
export into these files.
