from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routes.contact import router as contact_router
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    description="API for AudioStudio - Professional audio production services"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(contact_router)

@app.get("/", tags=["root"])
async def read_root():
    """Welcome endpoint"""
    return {
        "message": "Welcome to AudioStudio API",
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }

@app.get("/api/services", tags=["services"])
async def get_services():
    """Get available services"""
    return {
        "services": [
            {
                "id": "mixing",
                "name": "Mixing",
                "description": "Professional mixing services",
                "icon": "🎚️"
            },
            {
                "id": "mastering",
                "name": "Mastering",
                "description": "Professional mastering services",
                "icon": "🎯"
            },
            {
                "id": "recording",
                "name": "Recording & Interpretation",
                "description": "Recording and musical interpretation services",
                "icon": "🎤"
            },
            {
                "id": "consultation",
                "name": "Consultation",
                "description": "Production and creative consultation",
                "icon": "💬"
            }
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )
