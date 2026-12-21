"""Run gh-space-shooter with a custom color theme. Usage: themed_shooter.py THEME <gh-space-shooter args...>"""
import sys
from gh_space_shooter.game import render_context as rc
from gh_space_shooter import cli

THEMES = {
    "holo": dict(enemy_colors={1: (13, 148, 136), 2: (37, 99, 235), 3: (139, 92, 246), 4: (244, 114, 182)},
                 ship_color=(240, 246, 252), bullet_color=(45, 212, 191)),
    "aurora": dict(enemy_colors={1: (30, 58, 138), 2: (29, 78, 216), 3: (45, 212, 191), 4: (153, 246, 228)},
                   ship_color=(244, 114, 182), bullet_color=(250, 204, 21)),
}

theme = THEMES[sys.argv.pop(1)]

def themed():
    return rc.RenderContext(cell_size=12, cell_spacing=3, padding=40,
                            background_color=(13, 17, 23), grid_color=(22, 27, 34), **theme)

rc.RenderContext.darkmode = staticmethod(themed)
cli.app()
