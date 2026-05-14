from fastapi import APIRouter, HTTPException, status
from app.schemas import ContactFormRequest, NewsletterRequest, MessageResponse
from app.email_service import send_contact_email, send_newsletter_confirmation
import logging
from datetime import datetime
import uuid

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["contact"])

# In-memory storage (replace with database in production)
contacts_db = {}
newsletters_db = set()

@router.post("/contact", response_model=MessageResponse)
async def submit_contact_form(request: ContactFormRequest):
    """
    Submit a contact form
    
    - **name**: Your full name
    - **email**: Your email address
    - **phone**: Your phone number (optional)
    - **service**: Service interested in (mixing, mastering, recording, consultation, other)
    - **budget**: Estimated budget (optional)
    - **message**: Your message
    """
    try:
        # Generate ID
        contact_id = str(uuid.uuid4())
        
        # Store in database
        contacts_db[contact_id] = {
            "name": request.name,
            "email": request.email,
            "phone": request.phone,
            "service": request.service,
            "budget": request.budget,
            "message": request.message,
            "created_at": datetime.now(),
            "status": "pending"
        }
        
        # Send emails
        email_sent = await send_contact_email(
            name=request.name,
            email=request.email,
            service=request.service,
            message=request.message,
            phone=request.phone,
            budget=request.budget
        )
        
        if not email_sent:
            logger.warning(f"Email not sent for contact {contact_id}")
        
        return MessageResponse(
            message="Thank you for your message! We'll be in touch soon.",
            status="success"
        )
    
    except Exception as e:
        logger.error(f"Error processing contact form: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error processing your request"
        )

@router.post("/newsletter/subscribe", response_model=MessageResponse)
async def subscribe_newsletter(request: NewsletterRequest):
    """
    Subscribe to the newsletter
    
    - **email**: Your email address
    """
    try:
        email = request.email.lower()
        
        # Check if already subscribed
        if email in newsletters_db:
            return MessageResponse(
                message="You're already subscribed to our newsletter!",
                status="already_subscribed"
            )
        
        # Add to database
        newsletters_db.add(email)
        
        # Send confirmation email
        email_sent = await send_newsletter_confirmation(email)
        
        if not email_sent:
            logger.warning(f"Newsletter confirmation email not sent for {email}")
        
        return MessageResponse(
            message="Thank you for subscribing! Check your email for confirmation.",
            status="success"
        )
    
    except Exception as e:
        logger.error(f"Error processing newsletter subscription: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error processing your request"
        )

@router.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {
        "status": "healthy",
        "service": "AudioStudio API",
        "timestamp": datetime.now()
    }
