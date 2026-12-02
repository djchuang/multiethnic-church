import { getCollection, type CollectionEntry } from 'astro:content';
import taxonomy from '../data/wp/taxonomy.json';

export type Post = CollectionEntry<'blog'>;
export type Page = CollectionEntry<'pages'>;

/** Published posts, newest first. */
export async function getPosts(): Promise<Post[]> {
	const all = await getCollection('blog', ({ data }) => import.meta.env.DEV || !data.draft);
	return all.sort((a, b) => b.data.date.valueOf() - a.data.date.valueOf());
}

export function readingTime(body: string | undefined): number {
	const text = (body || '').replace(/<[^>]+>/g, ' ');
	const words = text.replace(/[`*_#>\[\]()!-]/g, ' ').split(/\s+/).filter(Boolean).length;
	return Math.max(1, Math.round(words / 220));
}

export function formatDate(d: Date): string {
	return d.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric', timeZone: 'UTC' });
}

// Tags and categories are stored by their WordPress slug; these give the display name.
export const categoryName = (slug: string) => (taxonomy.categories as Record<string, string>)[slug] ?? slug;
export const tagName = (slug: string) => (taxonomy.tags as Record<string, string>)[slug] ?? slug.replace(/-/g, ' ');

export const PER_PAGE = 10;

/** WordPress-style pagination: page 1 at `${base}`, later pages at `${base}page/N/`. */
export function wpPage<T>(items: T[], base: string, n: number) {
	const lastPage = Math.max(1, Math.ceil(items.length / PER_PAGE));
	const url = (p: number) => (p === 1 ? base : `${base}page/${p}/`);
	return {
		data: items.slice((n - 1) * PER_PAGE, n * PER_PAGE),
		currentPage: n,
		lastPage,
		prev: n > 1 ? url(n - 1) : undefined,
		next: n < lastPage ? url(n + 1) : undefined,
	};
}
export type WpPage<T> = ReturnType<typeof wpPage<T>>;

export const pageNumbers = (count: number) =>
	Array.from({ length: Math.max(0, Math.ceil(count / PER_PAGE) - 1) }, (_, i) => i + 2);
