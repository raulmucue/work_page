from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class ContactFormRequest(BaseModel):
    """Contact form submission"""
    name: str
    email: EmailStr
    phone: Optional[str] = None
    service: str
    budget: Optional[str] = None
    message: str

    class Config:
        json_schema_extra = {
            "example": {
                "name": "John Doe",
                "email": "john@example.com",
                "phone": "+1234567890",
                "service": "mixing",
                "budget": "1000",
                "message": "I'd like to mix my new track"
            }
        }

class NewsletterRequest(BaseModel):
    """Newsletter subscription"""
    email: EmailStr

    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com"
            }
        }

class ContactResponse(BaseModel):
    """Response for contact form"""
    id: str
    name: str
    email: str
    service: str
    created_at: datetime
    status: str = "pending"

    class Config:
        json_schema_extra = {
            "example": {
                "id": "123",
                "name": "John Doe",
                "email": "john@example.com",
                "service": "mixing",
                "created_at": "2024-01-01T00:00:00",
                "status": "pending"
            }
        }

class MessageResponse(BaseModel):
    """Generic message response"""
    message: str
    status: str = "success"

    class Config:
        json_schema_extra = {
            "example": {
                "message": "Thank you for your message",
                "status": "success"
            }
        }
