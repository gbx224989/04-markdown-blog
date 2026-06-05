---
title: Getting Started with Markdown Blog
date: 2024-01-20
tags: [tutorial, guide]
author: Blog Author
---

# Getting Started with Markdown Blog

This guide will help you set up and use the Markdown Blog Generator.

## Installation

Install the package using pip:

```bash
pip install -e .
```

## Creating Posts

Create a new Markdown file with front matter:

```markdown
---
title: My Post Title
date: 2024-01-20
tags: [python, blog]
author: Your Name
---

Your content here...
```

## Building the Site

Run the build command:

```bash
blog-build --input ./posts --output ./site
```

## Previewing

Start the development server:

```bash
blog-preview --dir ./site
```

Then open `http://localhost:8000` in your browser.

## Supported Features

| Feature | Description |
|---------|-------------|
| Front Matter | YAML metadata at the top of posts |
| Tags | Organize posts by tags |
| Code Blocks | Syntax highlighting with Pygments |
| RSS Feed | Automatic RSS feed generation |

## Markdown Syntax

You can use all standard Markdown features:

- **Bold text** and *italic text*
- [Links](https://example.com)
- Images
- Lists (ordered and unordered)
- Blockquotes
- Tables
- Code blocks with syntax highlighting

Happy blogging!
