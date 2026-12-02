// @ts-check
import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import pagefind from 'astro-pagefind';
import tailwindcss from '@tailwindcss/vite';
import attachmentRedirects from './src/data/wp/attachment-redirects.json' with { type: 'json' };

export default defineConfig({
	site: process.env.SITE_URL || 'https://multiethnic.church',
	base: '/',
	trailingSlash: 'always',
	integrations: [mdx(), sitemap(), pagefind()],
	markdown: { shikiConfig: { themes: { light: 'github-light', dark: 'github-dark' } } },
	vite: { plugins: [tailwindcss()] },
	// Old WordPress URLs that should keep working.
	redirects: {
		...attachmentRedirects, // attachment pages -> their image file
		'/articles-listing': '/articles/',
		'/feed': '/rss.xml',
	},
});
