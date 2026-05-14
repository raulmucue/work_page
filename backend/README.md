# AudioStudio Backend

API backend para AudioStudio - Servicios profesionales de audio.

## Setup

### Requisitos
- Python 3.11+
- Pipenv

### Instalación

```bash
# Instalar dependencias
pipenv install

# (opcional) Instalar dev dependencies
pipenv install --dev
```

### Configuración

1. Copia `.env.example` a `.env`:
```bash
cp .env.example .env
```

2. Edita `.env` con tu configuración (especialmente SMTP para emails)

### Ejecutar

#### Windows
```bash
run.bat
```

#### macOS/Linux
```bash
bash run.sh
```

O manualmente:
```bash
pipenv run uvicorn app.main:app --reload
```

El servidor estará disponible en `http://localhost:8000`

### Documentación de API

Una vez corriendo, visita:
- Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Estructura del Proyecto

```
backend/
├── app/
│   ├── main.py           # Aplicación principal
│   ├── config.py         # Configuración
│   ├── schemas.py        # Modelos Pydantic
│   ├── email_service.py  # Servicio de emails
│   └── routes/
│       └── contact.py    # Rutas de contacto
├── tests/                # Tests
├── Pipfile              # Dependencias
├── .env.example         # Ejemplo de configuración
└── README.md
```

## Endpoints

### Health Check
- `GET /api/health` - Verificar estado de la API

### Services
- `GET /api/services` - Listar servicios disponibles

### Contact
- `POST /api/contact` - Enviar formulario de contacto

### Newsletter
- `POST /api/newsletter/subscribe` - Suscribirse al newsletter

## Desarrollo

### Tests
```bash
pipenv run pytest
```

### Linting
```bash
pipenv run flake8 app
```

### Formatting
```bash
pipenv run black app
```

### Type checking
```bash
pipenv run mypy app
```

O ejecutar todo:
```bash
bash check.sh
```

## Variables de Entorno

Ver `.env.example` para todas las opciones disponibles.

### Email Configuration (Gmail)
1. Habilita "Less secure app access" o usa "App Passwords"
2. Actualiza SMTP_USER y SMTP_PASSWORD en .env
