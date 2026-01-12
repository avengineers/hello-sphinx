import os

### meta data #################################################################

project = "Hello Sphinx"
copyright= "2022, Alexander Mann-Wahrenberg (basejumpa)"
release = "0.1.0"

extensions = [
    'myst_parser',  # Add MyST parser for Markdown support
]

### markdown configuration ####################################################
# MyST parser configuration for Markdown files
source_suffix = {
    '.rst': 'restructuredtext',
    '.md': 'markdown',
}

# Configure MyST parser
myst_enable_extensions = [
    "html_image",
    "colon_fence",
    "deflist",
    "html_admonition",
    "replacements",
    "smartquotes",
    "substitution",
    "tasklist",
]

myst_heading_anchors = 3  # Generate anchors for headings h1-h3

### configuratin ##############################################################
# @see https://www.sphinx-doc.org/en/master/usage/configuration.html

numfig = True  # Fix: should be boolean, not string

### html config ###############################################################
html_theme = "sphinx_material"

html_sidebars = {
    "**": ["logo-text.html", "globaltoc.html", "localtoc.html", "searchbox.html"]
}

# Hide hyper link which leeds to the source of page displayed
html_show_sourcelink = True

html_theme_options = {
    'nav_title'    : f"Write like an Egyptian",
    'color_primary': 'teal',
    'color_accent' : 'yellow',

    'globaltoc_depth'        : 3,
    'globaltoc_collapse'     : 'true',
    'globaltoc_includehidden': 'true',
}

### plantuml config ###########################################################
extensions.append('sphinxcontrib.plantuml')
conf_location = os.path.realpath(os.path.dirname(__file__))

plantuml = f"plantuml.cmd {conf_location} -config {conf_location}/plantuml.config"
plantuml_output_format = 'svg'

### draw.io config ############################################################
# @see https://pypi.org/project/sphinxcontrib-drawio/
extensions.append('sphinxcontrib.drawio')

### mlx traceability config ###################################################
# @see https://melexis.github.io/sphinx-traceability-extension/configuration.html
extensions.append('mlx.traceability')

import mlx.traceability

html_static_path = [os.path.join(os.path.dirname(mlx.traceability.__file__), 'assets')]

