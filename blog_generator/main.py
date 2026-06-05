"""CLI entry point for the blog generator."""
import argparse
import sys
from pathlib import Path
from .parser import parse_all_posts
from .renderer import render_site


def build():
    """Build the blog from markdown files."""
    parser = argparse.ArgumentParser(
        description='Generate a static blog from Markdown files'
    )
    parser.add_argument(
        '--input', '-i',
        required=True,
        help='Input directory containing .md files'
    )
    parser.add_argument(
        '--output', '-o',
        required=True,
        help='Output directory for generated site'
    )
    
    args = parser.parse_args()
    
    input_dir = Path(args.input)
    if not input_dir.exists():
        print(f"Error: Input directory '{input_dir}' does not exist")
        sys.exit(1)
    
    print(f"Parsing posts from {input_dir}...")
    posts = parse_all_posts(input_dir)
    
    if not posts:
        print("No markdown files found!")
        sys.exit(1)
    
    print(f"Found {len(posts)} post(s)")
    
    print(f"Generating site to {args.output}...")
    output_path = render_site(posts, args.output)
    
    print(f"Blog generated successfully at {output_path}")
    print(f"  - {len(posts)} post(s)")
    print(f"  - Index page")
    print(f"  - Tag pages")
    print(f"  - RSS feed")
