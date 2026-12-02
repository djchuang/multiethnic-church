/*
Content collections for multiethnic.church.
- blog:  posts imported from WordPress (src/data/blog)
- pages: pages imported from WordPress (src/data/pages)

Every entry has a `permalink` — the exact URL path it had on WordPress
(e.g. "/about/"). Routes use it, so old links keep working.
https://docs.astro.build/en/guides/content-collections/
*/

import { SITE } from "./alkaline.config";
import { defineCollection, z } from "astro:content";
import { glob } from "astro/loaders";

const schema = z.object({
	authorId: z.number().default(1),
	title: z.string(),
	subtitle: z.string().optional(),
	description: z.string().default(SITE.description || ""),
	permalink: z.string(),
	pubDatetime: z.coerce.date().optional(),
	modDatetime: z.coerce.date().optional(),
	isDraft: z.boolean().optional(),
	categories: z.array(z.string()).default([]),
	tags: z.array(z.string()).default([]),
	cover: z.string().optional(),
	wpId: z.number().optional(),
});

export const collections = {
	blog: defineCollection({
		loader: glob({ pattern: "*.md", base: "./src/data/blog" }),
		schema,
	}),
	pages: defineCollection({
		loader: glob({ pattern: "*.md", base: "./src/data/pages" }),
		schema,
	}),
};
