import pathlib
import matplotlib.pyplot as plt

def _root() :
    here = pathlib.Path.cwd().resolve()
    for base in [here, here.parent, here.parent.parent] :
        if (base / '.env').exists() or (base / 'Notebooks').exists() :
            return base
    return here

def _user(root) :
    env = root / '.env'
    if not env.exists() :
        return ''
    for raw in env.read_text(encoding = 'utf-8').splitlines() :
        line = raw.strip()
        if not line or line.startswith('#') or '=' not in line :
            continue
        key, _, value = line.partition('=')
        if key.strip() == 'user' :
            return value.strip().strip('"').strip("'")
    return ''

Root = _root()
User = _user(Root)
Theme = 'Dark' if User == 'Hvllvix' else 'Light'

Palette = {
    'orange' : '#F4583E',
    'blue' : '#62C1FE',
    'purple' : '#8957E5',
    'green' : '#2EA043',
    'gold' : '#D29922',
    'pink' : '#F92672',
    'grey' : '#444C56',
}

Surfaces = {
    'Dark' : {'background' : '#22272E', 'surface' : '#2D333B', 'text' : '#FFFFFF', 'muted' : '#D0D7DE', 'line' : '#444C56', 'grid' : '#3A3F47', 'accent' : '#F4583E'},
    'Light' : {'background' : '#FFFFFF', 'surface' : '#F6F8FA', 'text' : '#000000', 'muted' : '#57606A', 'line' : '#D0D7DE', 'grid' : '#D8DEE4', 'accent' : '#0969DA'},
}

Colors = {**Surfaces[Theme], **Palette}

_style = Root / 'Notebooks' / 'Themes' / (Theme + '.mplstyle')
if _style.exists() :
    plt.style.use(str(_style))

_css = Root / 'Notebooks' / 'Themes' / (Theme + '.css')
ThemeCss = '<style>' + _css.read_text(encoding = 'utf-8') + '</style>' if _css.exists() else ''

def ApplyTheme() :
    if _style.exists() :
        plt.style.use(str(_style))
    return Theme
