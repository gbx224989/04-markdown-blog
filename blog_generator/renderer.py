"""Render HTML pages using Jinja2 templates."""
from pathlib import Path
from jinja2 import Environment, FileSystemLoader
import shutil


def get_templates_dir():
    """Get the path to the templates directory."""
    return Path(__file__).parent / 'templates'


def get_static_dir():
    """Get the path to the static directory."""
    return Path(__file__).parent / 'static'


def render_site(posts, output_dir):
    """Render the complete blog site."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    env = Environment(loader=FileSystemLoader(str(get_templates_dir())))
    
    static_src = get_static_dir()
    static_dst = output_path / 'static'
    if static_src.exists():
        if static_dst.exists():
            shutil.rmtree(static_dst)
        shutil.copytree(static_src, static_dst)
    
    all_tags = set()
    for post in posts:
        for tag in post['tags']:
            all_tags.add(tag)
    
    template = env.get_template('index.html')
    html = template.render(posts=posts, page_title='Blog')
    (output_path / 'index.html').write_text(html, encoding='utf-8')
    
    posts_dir = output_path / 'posts'
    posts_dir.mkdir(exist_ok=True)
    
    post_template = env.get_template('post.html')
    for post in posts:
        html = post_template.render(post=post, page_title=post['title'])
        (posts_dir / f"{post['slug']}.html").write_text(html, encoding='utf-8')
    
    tags_dir = output_path / 'tags'
    tags_dir.mkdir(exist_ok=True)
    
    tags_template = env.get_template('tags.html')
    tags_data = []
    for tag in sorted(all_tags):
        tag_posts = [p for p in posts if tag in p['tags']]
        tags_data.append({'name': tag, 'posts': tag_posts})
    
    html = tags_template.render(tags=tags_data, page_title='Tags')
    (tags_dir / 'index.html').write_text(html, encoding='utf-8')
    
    rss_template = env.get_template('rss.xml')
    rss = rss_template.render(posts=posts)
    (output_path / 'rss.xml').write_text(rss, encoding='utf-8')
    
    return output_path
