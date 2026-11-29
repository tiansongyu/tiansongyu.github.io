"""Sphinx project documentation configuration."""
from pathlib import Path

project = '达妙 DM-J8009P-2EC V1.1 参数手册'
language = 'zh_CN'
extensions = ['sphinx_rtd_theme', 'myst_nb', 'sphinxcontrib.mermaid', 'sphinx.ext.mathjax']
html_theme_path = ['_themes']
html_theme = 'mabel_handbook'
html_title = project
html_short_title = 'DM-J8009P-2EC V1.1'
html_baseurl = 'https://tiansongyu.github.io/dm-j8009p-2ec/'
html_static_path = ['_static']
html_css_files = ['custom.css']
html_search_language = 'zh'
html_search_options = {'dict': str(Path(__file__).parent / 'search-terms.txt')}
html_theme_options = {
    'navigation_depth': 3,
    'collapse_navigation': False,
    'sticky_navigation': True,
    'style_external_links': True,
}
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']
html_show_sourcelink = True
html_show_copyright = False
nitpicky = True

# MyST-NB registers MyST Markdown itself; do not also enable myst_parser.
myst_enable_extensions = ['dollarmath', 'colon_fence']
myst_heading_anchors = 3
nb_execution_mode = 'cache'
nb_execution_timeout = 60
nb_execution_raise_on_error = True
nb_execution_allow_errors = False
nb_execution_in_temp = True
mermaid_version = '11.12.2'
mermaid_use_local = 'vendor/mermaid/mermaid-module.js'
mathjax_path = 'vendor/mathjax/tex-svg.js'
mermaid_light_theme = 'base'
mermaid_dark_theme = 'base'
mermaid_init_config = {
    'startOnLoad': False, 'securityLevel': 'strict',
    'themeVariables': {
        'primaryColor': '#f4ead2', 'primaryTextColor': '#192328',
        'primaryBorderColor': '#896d39', 'lineColor': '#46565a',
        'secondaryColor': '#dbe7e6', 'tertiaryColor': '#fffdf6',
        'fontFamily': 'Jost, Microsoft YaHei, sans-serif',
    },
}
