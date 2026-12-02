/*
Content collections:
- blog:  posts imported from WordPress (src/content/blog)
- pages: pages imported from WordPress (src/content/pages); index.md is the home page

`permalink` is each entry's URL — the same path it had on WordPress — so old links keep working.
*/
import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const schema = z.object({
	title: z.string(),
	description: z.string().default(''),
	permalink: z.string(),
	date: z.coerce.date(),
	updated: z.coerce.date().optional(),
	categories: z.array(z.string()).default([]),
	tags: z.array(z.string()).default([]),
	cover: z.string().optional(),
	coverAlt: z.string().optional(),
	draft: z.boolean().default(false),
	wpId: z.number().optional(),
	// AI extras per post. Turn one on/off per post when it does (not) fit.
	ai: z
		.object({
			tldr: z.boolean().default(true),
			askAuthor: z.boolean().default(false),
			translate: z.boolean().default(true),
			quiz: z.boolean().default(false),
			readNext: z.boolean().default(true),
		})
		.default({ tldr: true, askAuthor: false, translate: true, quiz: false, readNext: true }),
	takeaways: z.array(z.string()).optional(),
});

export const collections = {
	blog: defineCollection({ loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/blog' }), schema }),
	pages: defineCollection({ loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/pages' }), schema }),
};
