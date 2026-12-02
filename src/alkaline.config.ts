
import type { Site, Author, Socials, NavEntry, Blog } from "./Types/types";

/**
 * @description This file contains the configuration for the Alkaline theme.
 * - There are quite a few settings, but they allow for a vast amount of automatization across the theme
 * @exports SITE - The site configuration object
 * @exports NAVIGATION - The navigation configuration object
 * @exports BLOG - The blog configuration object
 */

//  SITE socials - used for the site footer
// See: ./Types/types.ts for more info on author socials
export const socials: Socials[] = [
	{
		platform: "web",
		url: "https://djchuang.com",
	},
	{
		platform: "rss",
		url: "/rss.xml",
	},
];

export const AUTHORS: Author[] = [
	{
		id: 1,
		name: "DJ Chuang",
		socials: socials,
		email: null,
	},
];

export const SITE: Site = {
	title: "Multiethnic.Church",
	showTitleBackground: true,
	faviconSrc: "/favicon.png", // in public directory
	url: "https://multiethnic.church",
	ogImage: "/og-image.png", // in public directory
	author: AUTHORS[0].name, // Made with ❤️ by {your-name}
	description: "church resources for reaching all peoples",
	keywords: ["multiethnic church", "multicultural church", "multiracial church", "church diversity"],
	disableIndexing: false, // true for no indexing
	socials: socials,
	locale: "en_US",
	postsPerPage: 10,
	shikiConfig: {
		// ctrl+space for theme suggestions
		theme: "night-owl",
	},
	// I provide  Types for many of the top Google Fonts, edit or remove ./Types/google-fonts.d.ts to add/remove font types
	fonts: [
		{
			typeface: "serif",
			fontFamily: "SUSE",
			fontWeights: ["100..800"],
		},
		{
			typeface: "sans",
			fontFamily: "Roboto",
			fontWeights: ["100..900"],
			includeItalic: true,
		},
		{
			typeface: "mono",
			fontFamily: "Fira Code",
			fontWeights: [400, 500, 700],
		},
	],
	// Trouble with the fonts? It's likely because a font family name isn't EXACTLY correct or the font weights you're trying to fetch are not supported for that font family. For example, setting Fira Code with fontWeights: ["400...700"] will not work because Fira Code only supports 400, 500, and 700.
};

// TODO: "slug" is the more appropriate term  here but would require more changes throughout the theme

export const NAVIGATION: NavEntry[] = [
	{ href: "/", text: "Home" },
	{ href: "/articles/", text: "Articles" },
	{ href: "/books/", text: "Books" },
	{ href: "/events/", text: "Events" },
	{ href: "/resources/", text: "Resources" },
	{ href: "/about/", text: "About" },
	{ href: "/contact/", text: "Contact" },
];

export const BLOG: Blog = {
	title: "Articles",
	author: AUTHORS[0].name,
	description: SITE.description || "",
	keywords: SITE.keywords,
	postsPerPage: SITE.postsPerPage,
};

// export the name(s) of the collections as a list - must match the name of the collection in the ./Types/types.ts file
export const COLLECTION_NAMES_LIST = ["blog"] as const;
