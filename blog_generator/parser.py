"""Parse markdown files with YAML front matter."""
import re
import yaml
import markdown
from pathlib import Path


def parse_front_matter(content):
    """Extract YAML front matter from markdown content."""
    match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
    if match:
        try:
            meta = yaml.safe_load(match.group(1))
            body = content[match.end():]
            return meta or {}, body
        except yaml.YAMLError:
            return {}, content
    return {}, content


def parse_markdown_file(filepath):
    """Parse a single markdown file and return metadata + HTML."""
    path = Path(filepath)
    content = path.read_text(encoding='utf-8')
    
    meta, body = parse_front_matter(content)
    
    if 'title' not in meta:
        title_match = re.match(r'^#\s+(.+)', body)
        if title_match:
            meta['title'] = title_match.group(1)
        else:
            meta['title'] = path.stem.replace('-', ' ').replace('_', ' ').title()
    
    if 'date' not in meta:
        meta['date'] = 'Unknown'
    else:
        meta['date'] = str(meta['date'])
    
    if 'tags' not in meta:
        meta['tags'] = []
    elif isinstance(meta['tags'], str):
        meta['tags'] = [t.strip() for t in meta['tags'].split(',')]
    
    if 'author' not in meta:
        meta['author'] = 'Anonymous'
    
    extensions = ['codehilite', 'fenced_code', 'tables', 'toc', 'meta']
    extension_configs = {
        'codehilite': {
            'css_class': 'highlight',
            'linenums': False,
        }
    }
    md = markdown.Markdown(extensions=extensions, extension_configs=extension_configs)
    html = md.convert(body)
    
    slug = meta.get('slug', path.stem)
    
    return {
        'title': meta['title'],
        'date': meta['date'],
        'tags': meta['tags'],
        'author': meta['author'],
        'slug': slug,
        'html': html,
        'content': body,
    }


def parse_all_posts(input_dir):
    """Parse all markdown files in a directory."""
    input_path = Path(input_dir)
    posts = []
    
    for md_file in sorted(input_path.glob('*.md')):
        try:
            post = parse_markdown_file(md_file)
            posts.append(post)
        except Exception as e:
            print(f"Error parsing {md_file}: {e}")
    
    posts.sort(key=lambda p: p['date'] if p['date'] != 'Unknown' else '', reverse=True)
    return posts
