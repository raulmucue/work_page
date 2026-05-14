# AudioStudio - Web Profesional de Servicios de Audio

Página web moderna y profesional para servicios de mixing, mastering e interpretación musical. 
Construida con **Astro**, backend **FastAPI** y optimizada para rendimiento, estética y facilidad de mantenimiento.

## 🎯 Características

### Frontend (Astro)
- ✨ **Diseño moderno** con gradientes y efectos visuales
- 📱 **Completamente responsive** y mobile-first
- ⚡ **Rendimiento excelente** con estática generada
- 🎨 **Paleta de colores profesional** personalizable
- 🔧 **Componentes reutilizables** para fácil mantenimiento
- 🎵 **Componentes de embed** para audio, video, Spotify, SoundCloud, YouTube
- 📍 **Rutas estructuradas** para navegación clara
- 🎥 **SEO optimizado** con metaetiquetas

### Backend (FastAPI)
- 🚀 **API moderna y rápida**
- 📧 **Sistema de emails** para contactos y newsletter
- 🔒 **Validación de datos** con Pydantic
- 📝 **Documentación interactiva** (Swagger UI)
- 🌐 **CORS habilitado** para integración frontend

### Estructura de Páginas
- **Home** - Presentación de servicios y portfolio
- **Servicios** - Detalle de Mixing, Mastering e Interpretación
- **Portfolio** - Galería de trabajos realizados
- **Sobre mí** - Historia y experiencia profesional
- **Tienda** - Sección en desarrollo (presets, cursos, e-books)
- **Contacto** - Formulario y métodos de contacto

## 🚀 Quick Start

### Requisitos
- Node.js 18+ (frontend)
- Python 3.11+ (backend)
- Pipenv (para Python)

### Instalación Automática

**Windows:**
```bash
init.bat
```

**macOS/Linux:**
```bash
bash init.sh
```

### Instalación Manual

#### 1. Frontend (Astro)
```bash
cd frontend
npm install
npm run dev
```

Accede a http://localhost:4321

#### 2. Backend (FastAPI)
```bash
cd backend
pipenv install
pipenv run uvicorn app.main:app --reload
```

Accede a http://localhost:8000/docs para la documentación de API

## 📁 Estructura del Proyecto

```
work_page/
├── frontend/                 # Astro site
│   ├── src/
│   │   ├── pages/           # Rutas Astro
│   │   │   ├── index.astro
│   │   │   ├── servicios/
│   │   │   ├── portfolio/
│   │   │   ├── sobre-mi/
│   │   │   ├── contacto/
│   │   │   └── tienda/
│   │   ├── layouts/         # Layouts reutilizables
│   │   │   ├── BaseLayout.astro
│   │   │   └── MainLayout.astro
│   │   ├── components/      # Componentes Astro
│   │   │   ├── Header.astro
│   │   │   ├── Footer.astro
│   │   │   ├── HeroSection.astro
│   │   │   ├── ServiceCard.astro
│   │   │   ├── PortfolioCard.astro
│   │   │   └── EmbedComponent.astro
│   │   ├── styles/          # CSS global
│   │   │   └── global.css
│   │   └── data/            # Datos estáticos
│   ├── public/              # Archivos estáticos
│   ├── package.json
│   ├── astro.config.mjs
│   └── tsconfig.json
│
├── backend/                  # FastAPI
│   ├── app/
│   │   ├── main.py          # App principal
│   │   ├── config.py        # Configuración
│   │   ├── schemas.py       # Modelos Pydantic
│   │   ├── email_service.py # Servicio emails
│   │   └── routes/
│   │       └── contact.py   # Endpoints de contacto
│   ├── Pipfile              # Dependencias Python
│   ├── .env.example
│   ├── run.bat / run.sh
│   └── README.md
│
├── CUSTOMIZATION.md         # Guía de personalización
├── init.bat / init.sh       # Scripts de inicialización
└── README.md
```

## 🎨 Personalización Rápida

Ver [CUSTOMIZATION.md](CUSTOMIZATION.md) para guía detallada.

### Cambiar Colores
Edita `frontend/src/styles/global.css`:
```css
:root {
  --color-primary: #6d28d9;      /* Púrpura principal */
  --color-accent: #06b6d4;       /* Cyan */
}
```

### Agregar Información de Contacto
- Footer: `frontend/src/components/Footer.astro`
- Página Contacto: `frontend/src/pages/contacto/index.astro`

### Configurar Email
1. Copia `backend/.env.example` a `backend/.env`
2. Configura SMTP:
```
SMTP_USER=tu-email@gmail.com
SMTP_PASSWORD=tu-app-password
ADMIN_EMAIL=admin@example.com
```

## 📦 Componentes Disponibles

### ServiceCard - Para mostrar servicios
```astro
<ServiceCard
  title="Mixing"
  description="Balance perfecto de frecuencias"
  icon="🎚️"
  features={["Feature 1", "Feature 2"]}
  cta={{ text: "Saber más", href: "/servicios" }}
/>
```

### EmbedComponent - Para audio, video, Spotify, YouTube, SoundCloud
```astro
<!-- Audio local -->
<EmbedComponent type="audio" src="/sample.mp3" />

<!-- YouTube -->
<EmbedComponent type="youtube" src="dQw4w9WgXcQ" />

<!-- Spotify -->
<EmbedComponent type="spotify" src="track-id" />

<!-- SoundCloud -->
<EmbedComponent type="soundcloud" src="embed-url" />
```

### PortfolioCard - Para proyectos
```astro
<PortfolioCard
  title="Proyecto"
  category="Mixing"
  image="/image.jpg"
  description="Descripción"
  details={["Dato 1", "Dato 2"]}
/>
```

### HeroSection - Para secciones principales
```astro
<HeroSection
  heading="Título Principal"
  subheading="Subtítulo"
  cta={{ text: "CTA", href: "/" }}
/>
```

## 🔗 API Endpoints

### Health Check
```
GET /api/health
```

### Services
```
GET /api/services
```

### Contact Form
```
POST /api/contact
{
  "name": "string",
  "email": "email",
  "service": "string",
  "message": "string"
}
```

### Newsletter Subscription
```
POST /api/newsletter/subscribe
{
  "email": "email"
}
```

## 🆘 Troubleshooting

### Frontend no se ve
```bash
cd frontend
npm install
npm run dev
```

### Backend falla con emails
1. Verifica `.env` en `backend/`
2. Gmail requiere "App Passwords"
3. Prueba: `GET http://localhost:8000/api/health`

### CORS error
Actualiza `ALLOWED_ORIGINS` en `backend/.env`

## 📱 Mejores Prácticas

### Agregar Nueva Página
1. Crea `frontend/src/pages/nombre/index.astro`
2. Usa `MainLayout` para mantener header/footer
3. Agrega enlace en `Header.astro`

### Actualizar Portfolio
Edita `frontend/src/pages/portfolio/index.astro` y agrega `PortfolioCard`

### Agregar Nuevo Servicio
Edita `frontend/src/pages/servicios/index.astro`

## 🚀 Deployment

### Frontend (Vercel, Netlify, GitHub Pages)
```bash
cd frontend
npm run build
# Archivos listos en dist/
```

### Backend (Railway, Render, Heroku)
Backend deployable como API REST estándar de FastAPI

## 📚 Recursos

- [Astro Docs](https://docs.astro.build)
- [FastAPI Docs](https://fastapi.tiangolo.com)
- [CUSTOMIZATION.md](CUSTOMIZATION.md) - Guía detallada de personalización

---

**Hecho con ❤️ para profesionales del audio**
