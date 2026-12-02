// Site settings. The AI features read from here too.
export const site = {
	name: 'Multiethnic.Church',
	tagline: 'Church resources for reaching all peoples.',
	scene: 'Planting, developing and transitioning multiethnic churches.',
	description: 'Multiethnic.Church: an open, collaborative hub of articles, books, events and resources for planting, developing and transitioning multiethnic churches.',
	url: 'https://multiethnic.church/',
	repo: 'https://github.com/djchuang/multiethnic-church',
	language: 'en',
	author: {
		name: 'DJ Chuang',
		bio: 'Multiethnic.Church is an open-source collaborative initiative, currently managed by DJ Chuang.',
		// Used by "Ask the author" (turned off by default below, because many posts quote other writers).
		persona: 'You are the editor of Multiethnic.Church. Answer plainly, in two to four sentences, using only the post provided. Do not claim to be the person quoted in the post. If the post does not cover the question, say so.',
		links: { web: 'https://djchuang.com' },
	},
	nav: [
		{ href: '/articles/', label: 'Articles' },
		{ href: '/books/', label: 'Books' },
		{ href: '/events/', label: 'Events' },
		{ href: '/resources/', label: 'Resources' },
		{ href: '/about/', label: 'About' },
		{ href: '/contact/', label: 'Contact' },
	],
	ai: {
		// OneTag AI key. Public by design (it ships in the HTML and can only spend this site's allowance).
		// Without one, the site works normally and the AI buttons say they're not set up.
		// Add it as the ONETAG_KEY repo secret (Settings → Secrets and variables → Actions), or in .env for local use.
		key: import.meta.env.PUBLIC_ONETAG_KEY || 'YOUR_ONETAG_KEY',
		site: 'https://onetagai.com',
		languages: [
			{ code: 'en', label: 'English' },
			{ code: 'es', label: 'Español' },
			{ code: 'zh-Hans', label: '中文 (简体)' },
			{ code: 'zh-Hant', label: '中文 (繁體)' },
			{ code: 'ko', label: '한국어' },
			{ code: 'vi', label: 'Tiếng Việt' },
			{ code: 'tl', label: 'Tagalog' },
			{ code: 'pt-BR', label: 'Português' },
			{ code: 'fr', label: 'Français' },
		],
	},
	postsPerPage: 10,
} as const;

export const hasKey = !/^YOUR_/.test(site.ai.key) && site.ai.key.length > 0;
