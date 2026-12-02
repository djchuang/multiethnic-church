import rss from "@astrojs/rss";
import { SITE } from "@config";
import { getPosts } from "@utils/wp";

export async function GET(context) {
	const posts = await getPosts();
	return rss({
		title: SITE.title,
		description: SITE.description,
		site: context.site,
		items: posts.map((post) => ({
			title: post.data.title,
			pubDate: post.data.pubDatetime,
			description: post.data.description,
			link: post.data.permalink,
		})),
		customData: `<language>en-us</language>`,
	});
}
