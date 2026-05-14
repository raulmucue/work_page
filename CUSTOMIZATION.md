# Guía de Personalización y Extensión

Este documento proporciona guías específicas para personalizar y extender AudioStudio.

## 🎨 Personalización Rápida

### 1. Cambiar Logo y Branding

**Ubicación**: `frontend/src/components/Header.astro`

```astro
<a href="/" class="logo">
  <span class="logo-icon">♪</span>  <!-- Cambiar este símbolo -->
  <span class="logo-text">AudioStudio</span>  <!-- Cambiar nombre -->
</a>
```

**Cambiar favicon**: Reemplaza `/public/favicon.svg`

### 2. Actualizar Paleta de Colores

**Ubicación**: `frontend/src/styles/global.css` (líneas 1-20)

```css
:root {
  --color-primary: #6d28d9;      /* Cambiar a tu color principal */
  --color-accent: #06b6d4;       /* Cambiar a tu color secundario */
  --color-dark: #0f172a;         /* Fondo oscuro */
}
```

Todos los componentes heredarán automáticamente estos colores.

### 3. Cambiar Información de Contacto

**3.1 Footer** (`frontend/src/components/Footer.astro`):
```astro
const socialLinks = [
  { name: 'Instagram', url: 'tu-url', icon: '📷' },
  { name: 'SoundCloud', url: 'tu-url', icon: '🎵' },
  // ...
];
```

**3.2 Página Contacto** (`frontend/src/pages/contacto/index.astro`):
```astro
<a href="mailto:tu-email@example.com">tu-email@example.com</a>
<a href="tel:+123456789">Tu teléfono</a>
```

### 4. Actualizar Redes Sociales

En `Footer.astro` y `pages/contacto/index.astro`, edita:
```javascript
const socialLinks = [
  { name: 'Instagram', url: 'https://instagram.com/tu-usuario', icon: '📷' },
  { name: 'YouTube', url: 'https://youtube.com/@tu-canal', icon: '▶️' },
  // Agregar más redes sociales aquí
];
```

## 📄 Gestión de Contenido

### Agregar Nuevo Servicio

1. **Opción A: Editar página existente**

Edita `frontend/src/pages/servicios/index.astro` y agrega:

```astro
<div id="nuevo-servicio" class="service-detail">
  <div class="service-grid">
    <div class="service-text">
      <h2>🎵 Nuevo Servicio</h2>
      <p>Descripción del servicio...</p>
      <h3>Qué incluye:</h3>
      <ul class="service-list">
        <li>Característica 1</li>
        <li>Característica 2</li>
      </ul>
    </div>
    <div class="service-embeds">
      <EmbedComponent
        type="audio"
        src="/samples/service-sample.mp3"
        description="Ejemplo"
      />
    </div>
  </div>
</div>
```

2. **Opción B: Usar component en home**

En `frontend/src/pages/index.astro`, dentro de `.services-grid`:

```astro
<ServiceCard
  title="Nuevo Servicio"
  description="Descripción corta"
  icon="🎵"
  features={["Feature 1", "Feature 2"]}
  cta={{ text: "Saber más", href: "/servicios#nuevo" }}
/>
```

### Agregar Proyecto al Portfolio

Edita `frontend/src/pages/portfolio/index.astro` y agrega a `.portfolio-grid`:

```astro
<PortfolioCard
  title="Nombre del Proyecto"
  category="Mixing / Mastering / Grabación"
  image="/portfolio/proyecto.jpg"
  description="Breve descripción del proyecto"
  details={[
    'Artista: Nombre',
    'Género: Tipo',
    'Duración: X minutos',
    'Detalles técnicos'
  ]}
/>
```

### Actualizar Biografía

Edita `frontend/src/pages/sobre-mi/index.astro`:
- Sección "Quién soy"
- Lista de equipamiento
- Timeline de experiencia

## 🎵 Trabajar con Embeds

### Audio Local

```astro
<EmbedComponent
  type="audio"
  src="/samples/tu-audio.mp3"
  description="Tu descripción"
  height="60px"
/>
```

**Ubicación de archivos**: `frontend/public/samples/`

### YouTube

```astro
<EmbedComponent
  type="youtube"
  src="dQw4w9WgXcQ"  <!-- ID del video -->
  description="Sesión grabada"
/>
```

### Spotify

```astro
<EmbedComponent
  type="spotify"
  src="track-id"  <!-- ID de la canción -->
  description="Mi track en Spotify"
/>
```

Encuentra el ID en la URL: `spotify.com/track/[ID AQUÍ]`

### SoundCloud

```astro
<EmbedComponent
  type="soundcloud"
  src="https://w.soundcloud.com/player/?url=..."
  description="Mi proyecto"
/>
```

Obtén el embed URL en SoundCloud → Compartir → Incrustar

## 🔧 Backend - Extensiones

### Agregar Nuevo Endpoint

**1. Crea el endpoint en `backend/app/routes/nuevo.py`:**

```python
from fastapi import APIRouter
from app.schemas import YourSchema, YourResponse

router = APIRouter(prefix="/api", tags=["nuevo"])

@router.post("/nuevo-endpoint")
async def nuevo_endpoint(request: YourSchema) -> YourResponse:
    """Descripción del endpoint"""
    # Tu lógica aquí
    return YourResponse(...)
```

**2. Importa en `backend/app/main.py`:**

```python
from app.routes.nuevo import router as nuevo_router

app.include_router(nuevo_router)
```

### Agregar Modelo de Data

En `backend/app/schemas.py`:

```python
from pydantic import BaseModel

class MiDato(BaseModel):
    """Descripción"""
    campo1: str
    campo2: int
    
    class Config:
        json_schema_extra = {
            "example": {
                "campo1": "valor",
                "campo2": 123
            }
        }
```

### Conectar Base de Datos

El proyecto está listo para PostgreSQL. En `backend/.env`:

```
DATABASE_URL=postgresql://user:password@localhost/audiostudio
```

Reemplaza SQLite en `config.py`:

```python
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://...")
```

## 📨 Configurar Sistema de Emails

### Gmail con App Passwords

1. Habilita 2FA en tu cuenta Google
2. Genera "App Password": myaccount.google.com → Security → App passwords
3. En `backend/.env`:
```
SMTP_USER=tu-email@gmail.com
SMTP_PASSWORD=tu-app-password-de-16-caracteres
```

### SendGrid (Alternativa)

1. Crea cuenta en SendGrid
2. En `backend/app/email_service.py`:

```python
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

async def _send_email_sendgrid(to_email: str, subject: str, body: str):
    message = Mail(
        from_email=settings.SENDER_EMAIL,
        to_emails=to_email,
        subject=subject,
        html_content=body
    )
    sg = SendGridAPIClient(settings.SENDGRID_API_KEY)
    sg.send(message)
```

## 🛒 Preparar para Tienda

### Estructura Base Creada

La página `/tienda` ya existe en `frontend/src/pages/tienda/index.astro`

### Agregar Productos

```astro
<div class="product-item">
  <h3>Nombre del Preset</h3>
  <p class="price">$19.99</p>
  <p>Descripción del producto</p>
  <button class="button button-primary">Comprar</button>
</div>
```

### Integrar Stripe

1. Instala en backend: `pipenv install stripe`
2. Crea ruta de checkout
3. En frontend, agrega checkout.js de Stripe

## 📱 Mejorar para Móvil

El sitio es responsive, pero puedes optimizar más:

### Aumentar Altura de Botones
En `frontend/src/styles/global.css`:
```css
.button {
  padding: 1rem 1.5rem;  /* Más grande en móvil */
  min-height: 44px;       /* Apple's recomendación */
}
```

### Ajustar Font Sizes
```css
@media (max-width: 480px) {
  h1 { font-size: 1.5rem; }
  h2 { font-size: 1.25rem; }
}
```

## 🔍 SEO

### Actualizar Meta Tags

En cada página `.astro`:

```astro
<MainLayout
  title="Mixing Profesional - AudioStudio"
  description="Servicios de mixing y mastering de alta calidad"
  image="/og-image.jpg"
/>
```

### Crear Sitemap Automático

Astro genera automáticamente en `dist/sitemap-index.xml`

### Open Graph

Las metaetiquetas están configuradas en `BaseLayout.astro` - actualiza:
- `og:title`
- `og:description`
- `og:image`

## 🚀 Optimización de Rendimiento

### Optimizar Imágenes

```astro
<!-- Mejor -->
<img src="/imagen.webp" alt="descripción" />

<!-- Evitar -->
<img src="/imagen.jpg" alt="" />
```

Convierte a WebP: `cwebp imagen.jpg -o imagen.webp`

### Lazy Loading

Astro habilita loading="lazy" automáticamente en iframes.

## 📊 Analytics

### Agregar Google Analytics

En `frontend/src/layouts/BaseLayout.astro`, antes de `</head>`:

```html
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_ID');
</script>
```

## 🎓 Buenas Prácticas

### Nombrado de Componentes
- **Páginas**: `NombrePagina/index.astro`
- **Componentes**: `NombreComponente.astro`
- **Layouts**: `NombreLayout.astro`

### Organización CSS
- Global: `styles/global.css`
- Por componente: `<style>` blocks en archivos `.astro`

### Rutas de Archivos
- Imágenes: `public/`
- Audios: `public/samples/`
- Documentos: `public/docs/`

---

**¡Usa esta guía como referencia para personalizar tu sitio!**
