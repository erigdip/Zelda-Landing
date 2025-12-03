# Proyecto Web: Personajes de Zelda Ocarina of Time

Una página web interactiva y visualmente atractiva que muestra los personajes principales del videojuego "The Legend of Zelda: Ocarina of Time". La interfaz permite al usuario seleccionar un personaje (Link, Zelda o Ganondorf) para ver su información y una imagen representativa con animaciones suaves.

## Características

- **Selector de Personajes**: Navega entre Link, Zelda y Ganondorf.
- **Diseño Responsivo**: Se adapta a diferentes tamaños de pantalla, desde móviles hasta ordenadores de escritorio.
- **Animaciones Dinámicas**: Transiciones y efectos visuales creados con CSS para una experiencia de usuario fluida.
- **Estilo Moderno**: Interfaz estilizada con TailwindCSS y una tipografía personalizada (`Cinzel`).

## Tecnologías Utilizadas

- **Backend**: Python con el framework FastHTML.
- **Frontend**:
    - HTML generado desde Python.
    - TailwindCSS (a través de CDN) para el diseño.
    - Font Awesome para iconos.
    - Google Fonts para la tipografía.
- **Servidor**: Uvicorn (utilizado por FastHTML).

## Instalación y Ejecución

Sigue estos pasos para ejecutar el proyecto en tu máquina local.

1.  **Clona el repositorio:**
    ```bash
    git clone https://github.com/erigdip/Zelda-Landing.git
    cd Zelda-Landing
    ```

2.  **Crea y activa un entorno virtual:**
    ```bash
    # En Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Instala las dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Ejecuta la aplicación:**
    ```bash
    python main.py
    ```

5.  Abre tu navegador y visita `http://localhost:5001` (o el puerto que indique la consola).

## Autor

- **Erick Alejandro Gonzalez Acosta** - erigdip# Zelda-Landing