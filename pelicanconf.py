#!/usr/bin/env python
# -*- coding: utf-8 -*- #

AUTHOR = 'Sam Sulaimanov'
SITENAME = 'bitmorse.com'
SITESUBTITLE = 'Solving problems using rules of thumb that cause the best change in a poorly understood situation using available resources'
SITEURL = ''

PATH = 'content'

TIMEZONE = 'Europe/Paris'

DEFAULT_LANG = 'en'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
THEME = 'themes/nmnlist'


# Blogroll
LINKS = (('Octanis Instruments', 'https://www.octanis.ch'),
         ('Association Octanis', 'https://www.octanis.org/'),
        )

# Social widget
SOCIAL = (('Twitter', 'https://twitter.com/bitmorsebits'),
          ('LinkedIn', 'https://www.linkedin.com/in/samsulaimanov/'),)

DEFAULT_PAGINATION = 10

# Clean URLs (without .html extension)
ARTICLE_URL = '{slug}'
ARTICLE_SAVE_AS = '{slug}/index.html'

# Static files to copy
STATIC_PATHS = ['images', 'llms.txt']
EXTRA_PATH_METADATA = {
    'llms.txt': {'path': 'llms.txt'},
}

# Uncomment following line if you want document-relative URLs when developing
#RELATIVE_URLS = True