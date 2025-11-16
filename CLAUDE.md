# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a static website for bitmorse.com, built using Pelican (a Python-based static site generator). The site is authored by Sam Sulaimanov and is hosted on GitHub Pages.

## Password-Protected Articles

The site supports client-side encrypted articles. See [ENCRYPTION.md](ENCRYPTION.md) for full documentation on creating password-protected posts.

## Development Commands

**Prefer using Make commands** - The Makefile is the standard build tool and doesn't require extra Python dependencies.

### Using Make (Recommended)

- `make html` - Generate the website
- `make clean` - Remove generated files
- `make regenerate` - Regenerate files upon modification
- `make serve` - Serve site at http://localhost:8000 with auto-reload
- `make devserver` - Serve and regenerate together (watch for changes)
- `make publish` - Generate using production settings
- `make github` - Build and push to GitHub Pages

You can set `DEBUG=1` for debugging output and `RELATIVE=1` for relative URLs.

### Using Invoke (Alternative)

The project also includes Invoke tasks in `tasks.py`:

- `inv build` - Build local version of site
- `inv clean` - Remove all generated files from `output/`
- `inv serve` - Serve site at http://localhost:8000
- `inv livereload` - Automatically rebuild and reload browser on file changes
- `inv gh_pages` - Build and publish to GitHub Pages via `gh-pages` branch

## Architecture

### Configuration Files

- **pelicanconf.py** - Main development configuration
  - Sets site metadata (author, site name, timezone)
  - Defines theme path: `themes/nmnlist`
  - Content path: `content/`
  - Disables feed generation for development
  - Configures social links and blogroll

- **publishconf.py** - Production configuration
  - Imports and extends `pelicanconf.py`
  - Sets production SITEURL: `https://bitmorse.com`
  - Enables Atom feeds
  - Sets `DELETE_OUTPUT_DIRECTORY = True`

- **tasks.py** - Invoke task definitions
  - Defines all automation tasks
  - Configures local dev server (localhost:8000)
  - Sets up GitHub Pages deployment to `gh-pages` branch
  - Handles livereload with watching for .md/.rst content and theme files

### Directory Structure

- **content/** - Source content in Markdown/reStructuredText
  - `content/pages/` - Static pages (e.g., About page)
  - Article files go directly in `content/` root

- **themes/** - Pelican themes
  - `themes/nmnlist/` - Active theme (minimalist design)
  - `themes/basic/` - Alternative theme

- **output/** - Generated static site (gitignored)

### Build Process

1. Pelican reads content from `content/` directory
2. Applies theme from `themes/nmnlist/` (templates + static assets)
3. Generates static HTML/CSS/JS to `output/` directory
4. For production: uses `publishconf.py` which sets absolute URLs and enables feeds

### Deployment

The site deploys to GitHub Pages via the `gh-pages` branch:
- `make github` - Uses ghp-import and pushes to origin (recommended)
- `inv gh_pages` - Alternative using invoke with custom commit message

## Installation

Required dependencies:
```bash
pip install "pelican[markdown]"
pip install invoke
pip install livereload  # Optional, for livereload functionality
pip install ghp-import   # For GitHub Pages deployment
```

## Content Authoring

- Articles are Markdown files in `content/`
- Pages (About, etc.) go in `content/pages/`
- Pelican supports standard Markdown with metadata headers
- Default pagination: 10 items per page
