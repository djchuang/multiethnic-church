"""Convert a WordPress WXR export into Astro content for the Alkaline theme.

Usage: python3 -I convert.py EXPORT.xml REPO_DIR
"""
import sys, os, re, json, html
from urllib.parse import urlparse, unquote
import xml.etree.ElementTree as ET

SRC, REPO = sys.argv[1], sys.argv[2]
NS = {
    'wp': 'http://wordpress.org/export/1.2/',
    'content': 'http://purl.org/rss/1.0/modules/content/',
    'excerpt': 'http://wordpress.org/export/1.2/excerpt/',
    'dc': 'http://purl.org/dc/elements/1.1/',
}
SITE_RE = re.compile(r'https?://(?:www\.)?multiethnic\.church', re.I)
ch = ET.parse(SRC).getroot().find('channel')
items = ch.findall('item')

def t(it, tag):
    return it.findtext(tag, namespaces=NS) or ''

def meta(it):
    return {pm.findtext('wp:meta_key', namespaces=NS): pm.findtext('wp:meta_value', namespaces=NS) or ''
            for pm in it.findall('wp:postmeta', namespaces=NS)}

def path_of(url):
    p = urlparse(url).path or '/'
    p = p.split('#')[0]
    if not p.endswith('/'):
        p += '/'
    return p

# ---------- wpautop (simplified port of WordPress's) ----------
BLOCK = r'(?:table|thead|tfoot|caption|col|colgroup|tbody|tr|td|th|div|dl|dd|dt|ul|ol|li|pre|form|map|area|blockquote|address|math|style|p|h[1-6]|hr|fieldset|legend|section|article|aside|hgroup|header|footer|nav|figure|figcaption|details|menu|summary|iframe|script|object|embed)'

def wpautop(text):
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    if not text.strip():
        return ''
    pres = {}
    def keep_pre(m):
        k = f'<!--PRE{len(pres)}-->'; pres[k] = m.group(0); return k
    text = re.sub(r'<pre[\s\S]*?</pre>', keep_pre, text, flags=re.I)
    text = re.sub(r'<br\s*/?>\s*<br\s*/?>', '\n\n', text)
    text = re.sub(r'(<' + BLOCK + r'[\s/>])', r'\n\n\1', text, flags=re.I)
    text = re.sub(r'(</' + BLOCK + r'>)', r'\1\n\n', text, flags=re.I)
    text = re.sub(r'\n\n+', '\n\n', text)
    paras = [p.strip() for p in re.split(r'\n\s*\n', text) if p.strip()]
    out = []
    for p in paras:
        if re.match(r'^</?' + BLOCK + r'[\s/>]', p, re.I) or p.startswith('<!--PRE') or re.match(r'^\[/?caption', p):
            out.append(p)
        else:
            out.append('<p>' + p.replace('\n', '<br />\n') + '</p>')
    text = '\n\n'.join(out)
    for k, v in pres.items():
        text = text.replace(k, v)
    return text

def yt_embed(url):
    m = re.search(r'(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/)([\w-]{6,})', url)
    if m:
        return (f'<div class="video-embed"><iframe src="https://www.youtube.com/embed/{m.group(1)}" '
                'title="YouTube video" loading="lazy" allowfullscreen></iframe></div>')
    m = re.search(r'vimeo\.com/(?:video/)?(\d+)', url)
    if m:
        return (f'<div class="video-embed"><iframe src="https://player.vimeo.com/video/{m.group(1)}" '
                'title="Vimeo video" loading="lazy" allowfullscreen></iframe></div>')
    return None

def convert_body(raw, slug):
    body = raw
    gutenberg = '<!-- wp:' in body
    # embeds (block editor)
    def wp_embed(m):
        url = m.group(1)
        e = yt_embed(url)
        return e or f'<p><a href="{url}">{url}</a></p>'
    body = re.sub(r'<figure class="wp-block-embed[^"]*"[^>]*>\s*<div class="wp-block-embed__wrapper">\s*(\S+?)\s*</div>[\s\S]*?</figure>', wp_embed, body)
    body = re.sub(r'<!--\s*/?wp:[\s\S]*?-->', '', body)
    # shortcodes
    def caption(m):
        inner = m.group(2).strip()
        mm = re.match(r'^((?:<a[^>]*>\s*)?<img[^>]*>(?:\s*</a>)?)([\s\S]*)$', inner)
        if mm:
            return f'<figure class="wp-caption">{mm.group(1)}<figcaption>{mm.group(2).strip()}</figcaption></figure>'
        return inner
    body = re.sub(r'\[caption([^\]]*)\]([\s\S]*?)\[/caption\]', caption, body)
    def soundcloud(m):
        url = re.search(r'url="?([^"\s\]]+)', m.group(0))
        if not url: return ''
        u = html.escape(url.group(1))
        return f'<iframe width="100%" height="166" scrolling="no" frameborder="no" loading="lazy" src="https://w.soundcloud.com/player/?url={u}"></iframe>'
    body = re.sub(r'\[soundcloud[^\]]*\](?:[\s\S]*?\[/soundcloud\])?', soundcloud, body)
    body = re.sub(r'\[mdi-icon[^\]]*\]\s*', '', body)
    body = re.sub(r'\[contact-form\][\s\S]*?\[/contact-form\]', '', body)
    body = re.sub(r'\[link-library[^\]]*\]', '', body)
    body = body.replace('{{CODE-goodreads-grid}}', '')
    # bare oEmbed URLs on their own line (classic editor)
    def bare(m):
        e = yt_embed(m.group(1))
        return '\n' + (e or m.group(0).strip()) + '\n'
    body = re.sub(r'(?m)^\s*(https?://(?:www\.)?(?:youtube\.com|youtu\.be|vimeo\.com)/\S+)\s*$', bare, body)
    if not gutenberg:
        body = wpautop(body)
    # internal links -> root-relative
    body = SITE_RE.sub('', body)
    body = re.sub(r'(href|src)=""', r'\1="/"', body)  # href="" was the site root
    if slug == 'contact':
        body += '\n\n<p>To get in touch, reach DJ Chuang at <a href="https://djchuang.com">djchuang.com</a>.</p>'
    body = re.sub(r'<p>\s*(&nbsp;)?\s*</p>', '', body)
    # Markdown safety: strip leading indentation so nothing turns into a code block,
    # and collapse blank lines.
    lines = [l.strip() for l in body.split('\n')]
    body = '\n'.join(lines)
    body = re.sub(r'\n{3,}', '\n\n', body).strip()
    return body

def text_excerpt(htmlbody, n=180):
    txt = re.sub(r'<[^>]+>', ' ', htmlbody)
    txt = html.unescape(re.sub(r'\s+', ' ', txt)).strip()
    if len(txt) <= n: return txt
    return txt[:n].rsplit(' ', 1)[0] + '…'

def yq(s):
    return json.dumps(s, ensure_ascii=False)

# ---------- index attachments ----------
attach = {}
for it in items:
    if t(it, 'wp:post_type') == 'attachment':
        attach[t(it, 'wp:post_id')] = it

uploads = set()
def collect_uploads(s):
    for m in re.finditer(r'/wp-content/uploads/[^"\'\s<>)\]]+', s):
        u = m.group(0).rstrip('.,;')
        uploads.add(unquote(u.split('?')[0]))

used_paths = {}
posts_out, pages_out = [], []
SPECIAL_PAGES = {'/', '/blog/', '/articles/', '/resources/'}

for it in items:
    pt, st = t(it, 'wp:post_type'), t(it, 'wp:status')
    if pt not in ('post', 'page') or st != 'publish':
        continue
    title = html.unescape(it.findtext('title') or '')
    link = it.findtext('link') or ''
    path = path_of(link)
    slug = unquote(t(it, 'wp:post_name'))
    m = meta(it)
    raw = t(it, 'content:encoded')
    body = convert_body(raw, slug)
    collect_uploads(body)
    excerpt = html.unescape(re.sub(r'<[^>]+>', '', t(it, 'excerpt:encoded'))).strip()
    desc = excerpt or text_excerpt(body) or title
    cover = None
    tid = m.get('_thumbnail_id')
    if tid and tid in attach:
        cu = SITE_RE.sub('', t(attach[tid], 'wp:attachment_url'))
        if cu.startswith('/wp-content/uploads/'):
            cover = cu; uploads.add(unquote(cu))
    cats, tags = [], []
    for c in it.findall('category'):
        if c.get('domain') == 'category':
            cats.append((c.get('nicename'), html.unescape(c.text or '')))
        elif c.get('domain') == 'post_tag':
            tags.append((c.get('nicename'), html.unescape(c.text or '')))
    date = t(it, 'wp:post_date')
    mod = t(it, 'wp:post_modified')
    used_paths[path] = title
    rec = dict(title=title, path=path, slug=slug, body=body, desc=desc, cover=cover,
               cats=cats, tags=tags, date=date, mod=mod, pt=pt, id=t(it, 'wp:post_id'))
    (posts_out if pt == 'post' else pages_out).append(rec)

def write_entry(folder, rec):
    fname = re.sub(r'[^\w\-]+', '-', rec['path'].strip('/') or 'index').strip('-') or 'index'
    fm = ['---',
          f'title: {yq(rec["title"])}',
          f'permalink: {yq(rec["path"])}',
          f'description: {yq(rec["desc"])}',
          f'pubDatetime: {yq(rec["date"].replace(" ", "T"))}']
    if rec['mod'] and rec['mod'] != rec['date']:
        fm.append(f'modDatetime: {yq(rec["mod"].replace(" ", "T"))}')
    if rec['pt'] == 'post':
        fm.append('categories: ' + yq([c[0] for c in rec['cats']]))
        fm.append('tags: ' + yq([x[0] for x in rec['tags']]))
    if rec['cover']:
        fm.append(f'cover: {yq(rec["cover"])}')
    fm.append(f'wpId: {rec["id"]}')
    fm.append('---')
    with open(os.path.join(REPO, 'src/data', folder, fname + '.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(fm) + '\n\n' + rec['body'] + '\n')

for r in posts_out:
    write_entry('blog', r)
for r in pages_out:
    if r['path'] == '/':
        r['path'] = '/'; write_entry('pages', r)
    elif r['path'] in ('/blog/', '/articles/', '/resources/'):
        # These URLs get custom routes; keep the intro text for /resources/
        if r['path'] == '/resources/':
            write_entry('pages', r)
        continue
    else:
        write_entry('pages', r)

# ---------- taxonomy names ----------
cat_names, tag_names = {}, {}
for it in ch.findall('wp:category', namespaces=NS):
    cat_names[t(it, 'wp:category_nicename')] = html.unescape(t(it, 'wp:cat_name'))
for it in ch.findall('wp:tag', namespaces=NS):
    tag_names[t(it, 'wp:tag_slug')] = html.unescape(t(it, 'wp:tag_name'))
for r in posts_out:
    for s, n in r['cats']: cat_names.setdefault(s, n)
    for s, n in r['tags']: tag_names.setdefault(s, n)

# ---------- link library -> resources.json ----------
links = []
for it in items:
    if t(it, 'wp:post_type') != 'link_library_links' or t(it, 'wp:status') != 'publish':
        continue
    m = meta(it)
    cat = next(((c.get('nicename'), html.unescape(c.text or '')) for c in it.findall('category')
                if c.get('domain') == 'link_library_category'), ('other', 'Other'))
    url = m.get('link_url') or it.findtext('link') or ''
    url = re.sub(r'^https?://(?:www\.)?multiethnic\.church(?=/)', '', url)
    links.append(dict(title=html.unescape(it.findtext('title') or ''), url=url,
                      description=html.unescape(m.get('link_description', '')).strip(),
                      category=cat[1], categorySlug=cat[0]))
links.sort(key=lambda l: (l['category'].lower(), l['title'].lower()))

# ---------- attachment page redirects ----------
redirects = {}
for aid, it in attach.items():
    p = path_of(it.findtext('link') or '')
    file_url = SITE_RE.sub('', t(it, 'wp:attachment_url'))
    if not file_url.startswith('/wp-content/uploads/'):
        continue
    uploads.add(unquote(file_url))
    if p in used_paths or p == '/' or '?' in (it.findtext('link') or ''):
        continue
    redirects[p.rstrip('/')] = file_url

os.makedirs(os.path.join(REPO, 'src/data/wp'), exist_ok=True)
json.dump(dict(categories=cat_names, tags=tag_names), open(os.path.join(REPO, 'src/data/wp/taxonomy.json'), 'w'), indent=2, ensure_ascii=False)
json.dump(links, open(os.path.join(REPO, 'src/data/wp/resources.json'), 'w'), indent=2, ensure_ascii=False)
json.dump(dict(sorted(redirects.items())), open(os.path.join(REPO, 'src/data/wp/attachment-redirects.json'), 'w'), indent=2, ensure_ascii=False)
with open(os.path.join(REPO, 'wp-uploads.txt'), 'w') as f:
    f.write('\n'.join(sorted(uploads)) + '\n')
# every old URL we expect to keep working (for verification)
with open(os.path.join('/home/claude/scripts', 'expected-urls.txt'), 'w') as f:
    f.write('\n'.join(sorted(set(list(used_paths) + ['/blog/', '/articles/', '/resources/']))) + '\n')

print(f'posts {len(posts_out)}  pages {len(pages_out)}  links {len(links)}  redirects {len(redirects)}  uploads {len(uploads)}')
print('cats', cat_names); print('tags', len(tag_names))
