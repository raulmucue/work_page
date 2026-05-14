import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config import settings
import logging

logger = logging.getLogger(__name__)

async def send_contact_email(
    name: str,
    email: str,
    service: str,
    message: str,
    phone: str = None,
    budget: str = None
) -> bool:
    """
    Send contact form email to admin and confirmation to user
    """
    try:
        # Email to admin
        admin_subject = f"Nueva solicitud de contacto: {service}"
        admin_body = f"""
        <h2>Nueva solicitud de contacto</h2>
        <p><strong>Nombre:</strong> {name}</p>
        <p><strong>Email:</strong> {email}</p>
        <p><strong>Teléfono:</strong> {phone or 'No proporcionado'}</p>
        <p><strong>Servicio:</strong> {service}</p>
        <p><strong>Presupuesto:</strong> {budget or 'No especificado'}</p>
        <p><strong>Mensaje:</strong></p>
        <p>{message}</p>
        """
        
        await _send_email(
            to_email=settings.ADMIN_EMAIL,
            subject=admin_subject,
            body=admin_body
        )
        
        # Confirmation email to user
        user_subject = "Hemos recibido tu mensaje - AudioStudio"
        user_body = f"""
        <h2>¡Gracias por tu mensaje!</h2>
        <p>Hola {name},</p>
        <p>Hemos recibido tu solicitud de contacto para el servicio de <strong>{service}</strong>.</p>
        <p>Nos pondremos en contacto contigo lo antes posible en el email <strong>{email}</strong>.</p>
        <p>Saludos,<br>AudioStudio</p>
        """
        
        await _send_email(
            to_email=email,
            subject=user_subject,
            body=user_body
        )
        
        return True
    except Exception as e:
        logger.error(f"Error sending email: {str(e)}")
        return False

async def send_newsletter_confirmation(email: str) -> bool:
    """
    Send newsletter subscription confirmation
    """
    try:
        subject = "Confirmación de suscripción - AudioStudio"
        body = f"""
        <h2>¡Suscripción confirmada!</h2>
        <p>Gracias por suscribirte a nuestro newsletter.</p>
        <p>Te notificaremos cuando nuestra tienda esté lista con ofertas especiales y contenido exclusivo.</p>
        <p>Saludos,<br>AudioStudio</p>
        """
        
        await _send_email(
            to_email=email,
            subject=subject,
            body=body
        )
        
        return True
    except Exception as e:
        logger.error(f"Error sending newsletter email: {str(e)}")
        return False

async def _send_email(to_email: str, subject: str, body: str) -> bool:
    """
    Internal method to send email
    """
    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = settings.SENDER_EMAIL
        msg["To"] = to_email
        
        part = MIMEText(body, "html")
        msg.attach(part)
        
        with smtplib.SMTP(settings.SMTP_SERVER, settings.SMTP_PORT) as server:
            server.starttls()
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.sendmail(settings.SENDER_EMAIL, to_email, msg.as_string())
        
        return True
    except Exception as e:
        logger.error(f"SMTP Error: {str(e)}")
        return False
