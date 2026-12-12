"""Render trusted writing sources and refresh the static site index."""
import argparse
from datetime import date, datetime
from html import escape
from pathlib import Path
import re
from string import Template
import xml.etree.ElementTree as ET

import frontmatter
import markdown
from latex2mathml.converter import convert

ROOT = Path(__file__).resolve().parent
DOMAIN = 'https://www.navidmirnouri.com'
SOURCES = ROOT / 'writing'
RELATED = {'mcp': 'mcp-behave', 'voice': 'Persian voice agent', 'rag': 'AdaptiveRAG',
           'vec': 'vecdbc', 'gemma': 'Gemma', 'stack': 'Engineering domains'}


def parse_date(value):
    display = str(value).split(' · ')[0]
    for fmt in ('%Y-%m-%d', '%B %d, %Y', '%B %Y'):
        try:
            return datetime.strptime(display, fmt)
        except ValueError:
            pass
    raise ValueError(f'Unknown post date {display}')


def render_markdown(text):
    """Allow display equations in math fences and highlight other fenced code."""
    def fence(match):
        if match[1] == 'math':
            return '<div class="formula-block">' + convert(match[2], display='block') + '</div>'
        return match[0]

    text = re.sub(r"^`{3}([^\n]*)\n(.*?)^`{3}$",
                  fence, text, flags=re.M | re.S)
    return markdown.markdown(text, extensions=['fenced_code', 'codehilite', 'tables',
                                                'footnotes', 'toc', 'sane_lists'],
                             extension_configs={'codehilite': {'guess_lang': False}})


def build():
    template = Template((ROOT / 'post_template.html').read_text())
    entries = []
    urls = ['/', '/vps-mcp/', '/knowledge-graph', '/mcp-behave/']
    rss_file = ROOT / 'feed.xml'
    ET.register_namespace('atom', 'http://www.w3.org/2005/Atom')
    rss = ET.parse(rss_file)
    channel = rss.find('channel')
    channel.find('link').text = DOMAIN + '/'
    channel.find('{http://www.w3.org/2005/Atom}link').set('href', DOMAIN + '/feed.xml')
    existing = {Path(item.findtext('link')).stem: item for item in channel.findall('item')}
    for item in existing.values():
        channel.remove(item)
    seen = set()
    for source in sorted(SOURCES.glob('*')):
        if source.suffix not in {'.md', '.html'}:
            continue
        post = frontmatter.load(source)
        slug = source.stem
        if post.get('draft'):
            continue
        if slug in seen or not re.fullmatch('[a-z0-9-]+', slug):
            raise ValueError(f'Duplicate or invalid slug {slug}')
        seen.add(slug)
        path = f'/blog/{slug}.html'
        urls.append(path)
        content = render_markdown(post.content) if source.suffix == '.md' else post.content
        content = re.sub(r'<(pre|table)(?=[ >])', r'<\1 tabindex="0"', content)
        duration = post.get('read_time') or f'{max(1,round(len(post.content.split()) / 220))} min read'
        related = ''
        if key := post.get('related'):
            related = f'<a href="/#{key}">Related · {RELATED[key]} →</a>'
        fields = {k: escape(str(post[k])) for k in ('title', 'date', 'tagline', 'category')}
        output = template.substitute(**fields, duration=escape(duration), url=DOMAIN + path,
                                     content=content, related=related)
        (ROOT / path[1:]).write_text(output)
        stamp = parse_date(post['date'])
        item = existing.get(slug)
        if item is None:
            item = ET.Element('item')
            ET.SubElement(item, 'guid').text = DOMAIN + path
        for tag, value in [('title', post['title']), ('link', DOMAIN + path),
                           ('description', post['tagline']), ('category', post['category'])]:
            if item.find(tag) is None:
                ET.SubElement(item, tag)
            item.find(tag).text = value
        entry = (f'  <a class="entry" href="{path}"><time datetime="{stamp:%Y-%m}">'
                 f'{stamp:%b %Y}</time>{fields["title"]}</a>')
        entries.append((stamp, entry, item))

    entries.sort(key=lambda e: e[0], reverse=True)
    index = ROOT / 'index.html'
    start, end = '<!-- BLOG_LIST_START -->', '<!-- BLOG_LIST_END -->'
    before, rest = index.read_text().split(start)
    after = rest.split(end)[1]
    index.write_text(before + start + '\n' + '\n'.join(e[1] for e in entries) + '\n  ' + end + after)
    for _, _, item in entries:
        channel.append(item)
    if channel.find('lastBuildDate') is not None:
        channel.remove(channel.find('lastBuildDate'))
    ET.indent(rss)
    rss.write(rss_file, encoding='utf-8', xml_declaration=True)
    sitemap = ET.Element('urlset', xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    for url in urls:
        ET.SubElement(ET.SubElement(sitemap,'url'),'loc').text = DOMAIN + url
    ET.indent(sitemap)
    ET.ElementTree(sitemap).write(ROOT / 'sitemap.xml', encoding='utf-8', xml_declaration=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('command', choices=['new', 'all', 'build', 'update-index'], default='all', nargs='?')
    args = parser.parse_args()
    if args.command == 'new':
        title = input('Title? ').strip()
        slug = re.sub('[^a-z0-9]+', '-', title.lower()).strip('-')
        if not slug or (SOURCES / (slug + '.html')).exists():
            parser.error('Choose a unique title with Latin letters or numbers')
        post = frontmatter.Post('', title=title, date=date.today().isoformat(),
                                tagline='', category='Engineering', draft=True)
        with (SOURCES / (slug + '.md')).open('x') as out:
            out.write(frontmatter.dumps(post) + '\n')
    else:
        build()
