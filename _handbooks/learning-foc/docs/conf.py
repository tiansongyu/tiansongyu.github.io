project = '从三相交流到 FOC'
language = 'zh_CN'
extensions = ['sphinx_rtd_theme']
html_theme = 'mabel_handbook'
html_theme_path = ['_themes']
html_title = project
html_short_title = project
html_theme_options = {'navigation_depth': 3, 'collapse_navigation': False}
html_static_path = ['_static']
html_css_files = ['custom.css']
html_js_files = ['field-lab.js', 'servo-lab.js']
html_search_language = 'zh'
from pathlib import Path
html_search_options = {'dict': str(Path(__file__).parent / 'search-terms.txt')}
html_show_sourcelink = True
html_show_copyright = False
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']
nitpicky = True
