# Markdown Blog Generator

A Python CLI tool that converts a folder of Markdown files into a complete static blog website.

## Features

- Reads .md files from a folder
- Supports YAML front matter (title, date, tags, author)
- Generates: index page (post listing), individual post pages, tag pages
- Built-in responsive CSS theme
- Code syntax highlighting via Pygments
- Simple dev server for preview
- RSS feed generation

## Install

```bash
pip install -e .
```

## Usage

```bash
blog-build --input ./posts --output ./site
blog-preview --dir ./site
```

## Directory Structure

```
your-blog/
├── posts/
│   ├── hello-world.md
│   └── getting-started.md
└── site/
    ├── index.html
    ├── posts/
    │   ├── hello-world.html
    │   └── getting-started.html
    ├── tags/
    │   └── index.html
    └── style.css
```

## Markdown Format

```markdown
---
title: My Post Title
date: 2024-01-15
tags: [python, blog]
author: Your Name
---

Your content here...
```
