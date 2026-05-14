# ✅ Setup Checklist - AudioStudio

## 🚀 Instalación Inicial

- [ ] Ejecutar `init.bat` (Windows) o `bash init.sh` (Mac/Linux)
- [ ] Verificar que npm y pipenv se instalaron correctamente
- [ ] Revisar mensajes de error si los hay

## 🔧 Configuración del Backend

- [ ] Copiar `backend/.env.example` a `backend/.env`
- [ ] Actualizar valores en `backend/.env`:
  - [ ] `SMTP_USER` - tu email
  - [ ] `SMTP_PASSWORD` - app password
  - [ ] `ADMIN_EMAIL` - email para recibir mensajes
  - [ ] `ALLOWED_ORIGINS` - URLs del frontend
- [ ] Para Gmail:
  - [ ] Habilitar 2FA en Google Account
  - [ ] Generar "App Password"
  - [ ] Copiar la contraseña de 16 caracteres a `.env`

## 🎨 Personalización Frontend

### Información Básica
- [ ] Cambiar nombre de empresa en `Header.astro` y `Footer.astro`
- [ ] Cambiar logo/símbolo (línea con `♪`)
- [ ] Actualizar email de contacto en `Footer.astro`
- [ ] Actualizar teléfono en `Footer.astro`

### Colores
- [ ] Editar `frontend/src/styles/global.css` (líneas 1-20)
- [ ] Cambiar `--color-primary` a tu color principal
- [ ] Cambiar `--color-accent` a tu color secundario

### Contenido
- [ ] Actualizar contenido en `pages/index.astro`
- [ ] Agregar servicios reales en `pages/servicios/index.astro`
- [ ] Agregar proyectos en `pages/portfolio/index.astro`
- [ ] Actualizar biografía en `pages/sobre-mi/index.astro`
- [ ] Actualizar información de contacto en `pages/contacto/index.astro`

### Redes Sociales
- [ ] En `Footer.astro`, actualizar URLs de redes sociales
- [ ] En `pages/contacto/index.astro`, actualizar URLs
- [ ] Agregar más redes si es necesario

## 🎵 Contenido Multimedia

- [ ] Crear carpeta `frontend/public/portfolio/` si no existe
- [ ] Agregar imágenes de proyectos (JPEG o WebP)
- [ ] Crear carpeta `frontend/public/samples/` si no existe
- [ ] Agregar archivos de audio (MP3)
- [ ] Reemplazar URLs de SoundCloud/YouTube en componentes

## 🧪 Verificación

### Frontend
- [ ] `cd frontend && npm run dev`
- [ ] Abrir http://localhost:4321
- [ ] Verificar que se ve bien
- [ ] Revisar responsive en móvil (F12 → Mobile)
- [ ] Probar navegación en todas las páginas
- [ ] Probar menú móvil

### Backend
- [ ] `cd backend && pipenv run uvicorn app.main:app --reload`
- [ ] Abrir http://localhost:8000/docs
- [ ] Verificar endpoints en Swagger
- [ ] Probar Health Check: GET `/api/health`
- [ ] Probar Services: GET `/api/services`

### Formularios
- [ ] Probar formulario de contacto en `/contacto`
- [ ] Verificar que funciona (sin configurar SMTP, mostrará OK localmente)
- [ ] Probar suscripción a newsletter en `/tienda`

## 📊 (Opcional) Conectar Frontend a Backend

Si quieres que los formularios envíen realmente a tu API:

En `frontend/src/pages/contacto/index.astro`, busca el comentario `// Aquí es donde enviarías`:

```javascript
const response = await fetch('http://localhost:8000/api/contact', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify(data)
});
```

En `frontend/src/pages/tienda/index.astro`, hacer lo similar para newsletter.

## 🌐 Próximos Pasos

### Antes de Publicar
- [ ] Actualizar `site` en `astro.config.mjs` (línea 2)
- [ ] Agregar favicon personalizado en `frontend/public/favicon.svg`
- [ ] Crear imagen de Open Graph en `frontend/public/og-image.jpg`
- [ ] Revisar todos los textos por typos
- [ ] Probar en navegadores diferentes
- [ ] Verificar velocidad (Lighthouse)

### Deployment
- [ ] **Frontend**: Conectar repo a Vercel/Netlify
- [ ] **Backend**: Desplegar en Railway/Render/Heroku
- [ ] Actualizar `ALLOWED_ORIGINS` en backend para URLs de producción
- [ ] Configurar dominio personalizado
- [ ] Habilitar HTTPS

### Post-Launch
- [ ] Configurar Google Analytics
- [ ] Verificar sitemap
- [ ] Monitorear errores
- [ ] Recopilar feedback

## 📚 Documentación Rápida

- **Personalización detallada**: Ver `CUSTOMIZATION.md`
- **Componentes disponibles**: Ver `README.md` - Sección "Componentes"
- **API endpoints**: Ver `backend/README.md`
- **Cambiar contenido**: Editar archivos `.astro` en `frontend/src/pages/`

## 🆘 Troubleshooting

**Frontend no arranca:**
```bash
cd frontend
rm -rf node_modules
npm install
npm run dev
```

**Backend da error SMTP:**
- Verifica credenciales en `.env`
- Para Gmail, usa App Password (no contraseña normal)
- Verifica que SMTP_PORT sea 587 (TLS)

**CORS error en formularios:**
- Asegúrate que backend esté corriendo
- Verifica `ALLOWED_ORIGINS` en `backend/.env`
- Incluye `http://localhost:4321` durante desarrollo

**Componentes EmbedComponent no funcionan:**
- Verifica que el tipo sea correcto: `audio`, `youtube`, `spotify`, `soundcloud`, `video`
- Para YouTube: usa solo el ID (ej: dQw4w9WgXcQ, no la URL completa)
- Para audio: verifica que el archivo existe en `public/samples/`

---

**Tiempo estimado para completar este checklist: 1-2 horas**

**¡Buena suerte con tu web! 🎵**
