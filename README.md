# multiethnic.church

Static version of the former WordPress site at https://multiethnic.church, built with
[Astro](https://astro.build) and the [Astro AI Starter](https://github.com/fengyiqicoder/astro-ai-starter) theme
(MIT, see `LICENSE-astro-ai-starter`), hosted on GitHub Pages.

## Where things are

| What | Where |
| --- | --- |
| Posts (articles) | `src/content/blog/*.md` |
| Pages (About, Books, Events, Contact, …) | `src/content/pages/*.md` — `index.md` is shown on the home page |
| Resources page (old Link Library) | `src/data/wp/resources.json`, rendered by `src/pages/resources.astro` |
| Site name, tagline, nav menu, AI settings | `src/config.ts` |
| Look (colors, fonts) | `src/styles/global.css` |
| Images | `public/wp-content/uploads/…` (same paths as WordPress) |
| Old attachment-page URLs → image files | `src/data/wp/attachment-redirects.json` |

Each post/page has a `permalink` in its frontmatter. That is its URL, the same one it had on
WordPress, so old links keep working. To add a post, copy an existing file in
`src/content/blog/`, change the frontmatter, and write the body in Markdown or HTML.

Kept WordPress URLs: `/post-slug/`, `/page-slug/`, `/blog/`, `/blog/page/N/`,
`/category/NAME/` (+ `/page/N/`), `/tag/NAME/` (+ `/page/N/`), attachment pages,
and `/feed/` (redirects to `/rss.xml`).

## AI reading tools (optional)

Posts have TL;DR, Plain English and Translate buttons, and the ✦ button in the header
answers questions from the site's content. They run through [OneTag AI](https://onetagai.com).
Without a key the site works normally and the buttons say AI isn't set up. To turn them on,
get a free key at onetagai.com and add it as the repository secret `ONETAG_KEY`
(Settings → Secrets and variables → Actions), then re-run the deploy. The key is public by
design (it ends up in the page HTML) and can only spend that account's allowance.
Per post, `ai:` in the frontmatter switches features on or off.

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
