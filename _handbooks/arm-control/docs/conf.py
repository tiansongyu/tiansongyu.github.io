project = 'Dou3 机械臂控制手册'
language = 'zh_CN'
extensions = ['sphinx_rtd_theme']
html_theme_path = ['_themes']
html_theme = 'mabel_handbook'
html_theme_options = {'navigation_depth': 3, 'collapse_navigation': False}
html_show_copyright = False
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']
nitpicky = True

html_copy_source = False
html_show_sourcelink = False
html_domain_indices = False
html_use_index = False
html_title = project
html_baseurl = 'https://tiansongyu.github.io/arm-control/'

html_static_path = ['_static']
