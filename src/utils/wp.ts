import { getCollection, type CollectionEntry } from "astro:content";
import taxonomy from "../data/wp/taxonomy.json";

export type PostEntry = CollectionEntry<"blog">;

/** Published posts, newest first. */
export async function getPosts(): Promise<PostEntry[]> {
	const posts = await getCollection("blog", ({ data }) => !data.isDraft);
	return posts.sort(
		(a, b) => (b.data.pubDatetime?.valueOf() ?? 0) - (a.data.pubDatetime?.valueOf() ?? 0)
	);
}

export const categoryName = (slug: string) =>
	(taxonomy.categories as Record<string, string>)[slug] ?? slug;
export const tagName = (slug: string) =>
	(taxonomy.tags as Record<string, string>)[slug] ?? slug.replace(/-/g, " ");

export const PER_PAGE = 10;

/**
 * WordPress-style pagination: page 1 lives at `${base}`, later pages at
 * `${base}page/N/`. Returns the slice and prev/next URLs.
 */
export function wpPage<T>(items: T[], base: string, n: number) {
	const lastPage = Math.max(1, Math.ceil(items.length / PER_PAGE));
	const url = (p: number) => (p === 1 ? base : `${base}page/${p}/`);
	return {
		data: items.slice((n - 1) * PER_PAGE, n * PER_PAGE),
		currentPage: n,
		lastPage,
		url: {
			prev: n > 1 ? url(n - 1) : undefined,
			next: n < lastPage ? url(n + 1) : undefined,
		},
	};
}

export const pageNumbers = (count: number) =>
	Array.from({ length: Math.max(0, Math.ceil(count / PER_PAGE) - 1) }, (_, i) => i + 2);
