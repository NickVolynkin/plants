# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------

project = 'Home & Garden Database'
copyright = '2026, Nick Volynkin'
author = 'Nick Volynkin'
release = '0.1'

# -- General configuration ---------------------------------------------------

extensions = [
    'sphinx.ext.todo',
    'sphinx.ext.githubpages',
    'sphinx_copybutton',
    'sphinx_design',
    'lightbox',
]

# Photos open full-screen on click; ‹ › and the arrow keys go through all
# photos of the page, wrapping around at the ends.
lightbox_gallery = 'document'
lightbox_gallery_wrap = True

templates_path = ['_templates']
exclude_patterns = ['_templates/**']

language = 'en'

# Warn about every broken cross-reference: entries link to each other a lot.
nitpicky = True

# -- Options for HTML output -------------------------------------------------

html_theme = 'furo'
html_title = 'Home & Garden Database'
html_static_path = ['_static']
html_css_files = ['breadcrumbs.css', 'tables.css', 'photos.css', 'brand.css']
html_favicon = '_static/logo-dark.webp'
html_js_files = ['page-keys.js']
html_theme_options = {
    # Off: plain arrows step through photos in the lightbox. Pages are
    # navigated with Cmd+arrows instead, by _static/page-keys.js.
    'navigation_with_keys': False,
    # The logo follows the theme: Agave potatorum 'Medio-picta' P039 in the light
    # theme, Echeveria 'Black Prince' P025 with a ladybird in the dark one.
    'light_logo': 'logo-light.webp',
    'dark_logo': 'logo-dark.webp',
}

# -- Options for the todo extension ------------------------------------------

todo_include_todos = True

# -- Public site ---------------------------------------------------------------

project = html_title = "Nick's Plants"
html_use_index = False
html_extra_path = ['_extra']  # served at the site root, e.g. the Search Console file
html_sidebars = {'**': ['sidebar/brand.html', 'sidebar/scroll-start.html',
                        'sidebar/navigation.html', 'sidebar/scroll-end.html']}


def no_search(app):
    app.builder.search = False  # Sphinx then writes no search page or index


def setup(app):
    app.connect('builder-inited', no_search)
