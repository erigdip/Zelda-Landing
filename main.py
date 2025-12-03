from fasthtml.common import *
from starlette.staticfiles import StaticFiles

BASE_URL = "http://localhost:5001"

# --- Links ---
header_links = [
    Link(rel="preconnect", href="https://fonts.googleapis.com"),
    Link(rel="preconnect", href="https://fonts.gstatic.com", crossorigin=""),
    Link(href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700&display=swap", rel="stylesheet"),
    Link(rel="stylesheet", href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css"),
    Link(rel="icon", href="/images/logo.svg", type="image/svg+xml"),
]

custom_styles = Style("""
    .font-cinzel { font-family: 'Cinzel', serif; }
    body { background-color: #0a0a0a; margin: 0; padding: 0; font-family: 'Cinzel', serif; } 

    @keyframes slideInFromRight {
        from { transform: translateX(50%); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    .animate-slide-in { animation: slideInFromRight 0.8s cubic-bezier(0.16, 1, 0.3, 1) forwards; }
    .animate-fade-in { animation: fadeIn 0.8s ease-out forwards; }
""")

# --- Etiquetas meta ---
meta_tags = [
    Meta(name="viewport", content="width=device-width, initial-scale=1.0"),
    Meta(name="description", content="Personajes de Zelda Ocarina of Time"),
    Meta(name="author", content="Erick Alejandro Gonzalez Acosta"),
]

tlink = Script(src="https://cdn.tailwindcss.com")
app, rt = fast_app(hdrs=(tlink, *meta_tags, *header_links, custom_styles), live=True)

# --- Colores asociados a los personajes ---

COLOR_MAP = {
    'green': {'text': 'text-green-400', 'bg': 'bg-green-600/20', 'ring': 'ring-green-400'},
    'purple': {'text': 'text-purple-400', 'bg': 'bg-purple-600/20', 'ring': 'ring-purple-400'},
    'red': {'text': 'text-red-400', 'bg': 'bg-red-600/20', 'ring': 'ring-red-400'},
}

# --- Contenido de personajes ---

characters = [
    {
        "name": 'Link',
        "title": 'El Héroe del Tiempo',
        "description": 'Portador de la Trifuerza del Valor. Destinado a empuñar la Espada Maestra y frenar la amenaza de Hyrule.',
        "image": '/images/link.png',
        "color": 'green',
        "focus": 'object-center' 
    },
    {
        "name": 'Zelda',
        "title": 'La Princesa de Hyrule',
        "description": 'Portadora de la Trifuerza de la Sabiduría. Entrenada por Impa de los Sheikah, es la guía del Héroe.',
        "image": '/images/zelda.png',
        "color": 'purple',
        "focus": 'object-top'
    },
    {
        "name": 'Ganondorf',
        "title": 'El Rey Gerudo',
        "description": 'Portador de la Trifuerza del Poder. Busca conquistar Hyrule apoderándose de la Trifuerza completa.',
        "image": '/images/ganondorf.png',
        "color": 'red',
        "focus": 'object-top'
    }
]

selected_char_index = 0

# --- Componentes Visuales ---

def AppHeader():
    return Nav(
        A(Img(src="/images/logo.svg", alt="Trifuerza Logo", cls="h-8 w-auto opacity-80 hover:opacity-100 transition-opacity"), href="#"),
        Div(
            A("Acerca de", href="https://github.com/erigdip", cls="text-gray-400 hover:text-white transition-colors text-base font-bold tracking-widest uppercase font-cinzel"),
            A("Proyectos", href="https://erigdip.github.io/Omegacode-Weather/", cls="text-gray-400 hover:text-white transition-colors text-base font-bold tracking-widest uppercase font-cinzel"),
            A("Contacto", href="https://www.facebook.com/eaga.16", cls="text-gray-400 hover:text-white transition-colors text-base font-bold tracking-widest uppercase font-cinzel"),
            cls="hidden md:flex items-center gap-10"
        ),
        cls="fixed top-0 left-0 w-full z-50 bg-[#0a0a0a] border-b border-gray-900 flex items-center justify-between px-6 md:px-10 py-5"
    )

def LeftSide(character: dict):
    color_classes = COLOR_MAP.get(character['color'], {})
    return Div(
        Div(
            H2("THE LEGEND OF ZELDA OCARINA OF TIME", cls="text-xs md:text-base font-bold text-gray-500 font-cinzel tracking-[0.2em] mb-4"),
            H1(character['name'].upper(), cls=f"text-4xl md:text-6xl font-bold font-cinzel tracking-wider mb-4 {color_classes.get('text')} drop-shadow-lg"),
            P(character['title'], cls="text-lg md:text-xl text-white font-cinzel mb-6 opacity-90"),
            P(character['description'], cls="font-cinzel text-gray-400 leading-relaxed max-w-md text-sm md:text-base"),
            cls="flex flex-col items-start z-10"
        ),
        cls="flex flex-col justify-center px-8 md:px-12 h-full animate-fade-in"
    )

def RightSide(character: dict):
    return Div(
        Div(cls=f"absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[250px] h-[250px] md:w-[400px] md:h-[400px] blur-[80px] rounded-full opacity-20 {COLOR_MAP[character['color']]['bg']}"),
        Img(src=character['image'], alt=character['name'], 
            cls="relative z-10 max-h-[50vh] md:max-h-[65vh] object-contain drop-shadow-2xl animate-slide-in"),
        cls="relative h-full w-full flex items-center justify-center md:justify-end md:pr-8 overflow-visible" 
    )

def CharacterSelector(characters: list, active_index: int):
    def SelectorDot(character: dict, index: int, is_active: bool):
        color_classes = COLOR_MAP.get(character['color'], {})
        active_style = f"ring-2 {color_classes.get('ring')} scale-110 opacity-100 grayscale-0" if is_active else "opacity-40 grayscale hover:opacity-100 hover:grayscale-0"
        
        return A(
            Img(src=character['image'], cls=f"w-full h-full object-cover {character['focus']}"),
            href="#",
            hx_post=f"/select/{index}",
            hx_target="#card-inner-content",
            hx_swap="innerHTML",
            cls=f"relative z-50 w-12 h-12 md:w-16 md:h-16 rounded-full overflow-hidden transition-all duration-300 bg-gray-800 cursor-pointer {active_style}"
        )

    return Div(
        *[SelectorDot(char, i, i == active_index) for i, char in enumerate(characters)],
        cls="flex gap-4"
    )

def AppFooter():
    social_links = Div(
        A(I(cls="fa-brands fa-facebook text-2xl md:text-3xl lg:text-4xl text-gray-500 hover:text-white transition-colors"), href="https://www.facebook.com/eaga.16"),
        A(I(cls="fa-brands fa-github text-2xl md:text-3xl lg:text-4xl text-gray-500 hover:text-white transition-colors"), href="https://github.com/erigdip"),
        cls="flex gap-6 items-center",
    )
    return Footer(
        Div(
            P("© 2025 Nintendo. The Legend of Zelda es una marca registrada.", cls="text-gray-600 text-xs md:text-base font-bold font-cinzel"),
            social_links,
            cls="container mx-auto flex justify-between items-center px-6 md:px-10"
        ),
        cls="w-full bg-[#0a0a0a] py-6 border-t border-gray-900 mt-auto relative z-40"
    )

def CardContent(character: dict):
    return Div(
        Div(
            LeftSide(character),
            RightSide(character),
            cls="grid grid-cols-1 md:grid-cols-2 flex-1 items-center relative z-10"
        ),
        Div(
            CharacterSelector(characters, selected_char_index),
            cls="absolute bottom-10 left-8 md:left-16 z-50" 
        ),
        id="card-inner-content",
        cls="relative flex flex-col flex-1 h-full w-full" 
    )

@rt("/")
def get():
    current_char = characters[selected_char_index]
    return Titled("Zelda: Ocarina of Time",
        Body(
            AppHeader(),
            Main(
                Div(
                    Div(
                        Img(src="/images/background.png", alt="Background", 
                            cls="w-full h-full object-contain opacity-20"),
                        cls="absolute inset-0 z-0 pointer-events-none p-8 md:p-16 flex items-center justify-center"
                    ),                    
                    CardContent(current_char),                    
                    cls="bg-[#0f0f0f] w-full max-w-6xl h-[80vh] md:h-[75vh] rounded-[4%] shadow-2xl overflow-hidden flex flex-col border border-gray-800 relative"
                ),
                cls="flex-1 flex items-center justify-center p-4 pt-24 w-full"
            ),
            AppFooter(),
            cls="bg-[#0a0a0a] min-h-screen flex flex-col font-cinzel text-white w-full overflow-x-hidden"
        )
    )

@rt("/select/{char_id}")
def post(char_id: int):
    global selected_char_index
    if 0 <= char_id < len(characters):
        selected_char_index = char_id
    return CardContent(characters[selected_char_index])

if __name__ == "__main__":
    app.mount('/images', StaticFiles(directory='images'), name='images')
    serve()