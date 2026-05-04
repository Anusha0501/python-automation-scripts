"""
Email Sender - Automated email sending using SMTP
This script sends emails with proper error handling and environment variable management.
"""

import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
from pathlib import Path
from typing import Optional, List
import argparse


def load_env_variables():
    """
    Load environment variables from .env file.
    
    Returns:
        dict: Dictionary of environment variables
    """
    from dotenv import load_dotenv
    load_dotenv()
    
    return {
        'EMAIL_HOST': os.getenv('EMAIL_HOST', 'smtp.gmail.com'),
        'EMAIL_PORT': int(os.getenv('EMAIL_PORT', '587')),
        'EMAIL_ADDRESS': os.getenv('EMAIL_ADDRESS'),
        'EMAIL_PASSWORD': os.getenv('EMAIL_PASSWORD')
    }


def send_email(
    to_email: str,
    subject: str,
    body: str,
    html_body: Optional[str] = None,
    attachment_path: Optional[str] = None,
    from_email: Optional[str] = None,
    env_vars: Optional[dict] = None
) -> bool:
    """
    Send an email using SMTP.
    
    Args:
        to_email (str): Recipient email address
        subject (str): Email subject
        body (str): Plain text email body
        html_body (str, optional): HTML email body
        attachment_path (str, optional): Path to file attachment
        from_email (str, optional): Sender email (defaults to env EMAIL_ADDRESS)
        env_vars (dict, optional): Environment variables dictionary
        
    Returns:
        bool: True if email sent successfully, False otherwise
    """
    # Load environment variables if not provided
    if env_vars is None:
        env_vars = load_env_variables()
    
    # Validate required fields
    if not env_vars['EMAIL_ADDRESS'] or not env_vars['EMAIL_PASSWORD']:
        print("❌ Error: EMAIL_ADDRESS and EMAIL_PASSWORD must be set in .env file")
        return False
    
    from_email = from_email or env_vars['EMAIL_ADDRESS']
    
    # Create message
    message = MIMEMultipart("alternative")
    message["Subject"] = subject
    message["From"] = from_email
    message["To"] = to_email
    
    # Add plain text body
    text_part = MIMEText(body, "plain")
    message.attach(text_part)
    
    # Add HTML body if provided
    if html_body:
        html_part = MIMEText(html_body, "html")
        message.attach(html_part)
    
    # Add attachment if provided
    if attachment_path:
        try:
            attach_file(message, attachment_path)
        except Exception as e:
            print(f"❌ Error attaching file: {e}")
            return False
    
    # Send email
    try:
        context = ssl.create_default_context()
        
        with smtplib.SMTP(env_vars['EMAIL_HOST'], env_vars['EMAIL_PORT']) as server:
            server.starttls(context=context)
            server.login(env_vars['EMAIL_ADDRESS'], env_vars['EMAIL_PASSWORD'])
            server.sendmail(from_email, to_email, message.as_string())
        
        print(f"✅ Email sent successfully to {to_email}")
        return True
        
    except smtplib.SMTPAuthenticationError:
        print("❌ Authentication failed. Check email credentials.")
        return False
    except smtplib.SMTPException as e:
        print(f"❌ SMTP Error: {e}")
        return False
    except Exception as e:
        print(f"❌ Error sending email: {e}")
        return False


def attach_file(message: MIMEMultipart, file_path: str):
    """
    Attach a file to the email message.
    
    Args:
        message (MIMEMultipart): Email message object
        file_path (str): Path to file to attach
    """
    path = Path(file_path)
    
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    # Read file
    with open(file_path, "rb") as attachment:
        part = MIMEBase("application", "octet-stream")
        part.set_payload(attachment.read())
    
    # Encode file in ASCII characters
    encoders.encode_base64(part)
    
    # Add header
    part.add_header(
        "Content-Disposition",
        f"attachment; filename= {path.name}"
    )
    
    message.attach(part)


def send_bulk_email(
    recipients: List[str],
    subject: str,
    body: str,
    html_body: Optional[str] = None,
    env_vars: Optional[dict] = None
) -> dict:
    """
    Send the same email to multiple recipients.
    
    Args:
        recipients (List[str]): List of recipient email addresses
        subject (str): Email subject
        body (str): Plain text email body
        html_body (str, optional): HTML email body
        env_vars (dict, optional): Environment variables dictionary
        
    Returns:
        dict: Statistics of success/failure
    """
    results = {'success': 0, 'failed': 0}
    
    print(f"\n{'=' * 60}")
    print("BULK EMAIL SENDER")
    print(f"{'=' * 60}")
    print(f"📧 Total recipients: {len(recipients)}")
    print(f"{'=' * 60}\n")
    
    for i, recipient in enumerate(recipients, 1):
        print(f"[{i}/{len(recipients)}] Sending to {recipient}...")
        
        if send_email(recipient, subject, body, html_body, env_vars=env_vars):
            results['success'] += 1
        else:
            results['failed'] += 1
    
    # Print summary
    print(f"\n{'=' * 60}")
    print("SUMMARY:")
    print(f"{'=' * 60}")
    print(f"✅ Successful: {results['success']}")
    print(f"❌ Failed: {results['failed']}")
    print(f"{'=' * 60}\n")
    
    return results


def main():
    """Main function with command-line interface."""
    parser = argparse.ArgumentParser(
        description='Send emails using SMTP'
    )
    parser.add_argument(
        '--to',
        type=str,
        help='Recipient email address'
    )
    parser.add_argument(
        '--subject',
        type=str,
        default='Test Email from Python',
        help='Email subject'
    )
    parser.add_argument(
        '--body',
        type=str,
        default='This is a test email sent from Python automation script.',
        help='Email body'
    )
    parser.add_argument(
        '--html',
        type=str,
        help='HTML body for email'
    )
    parser.add_argument(
        '--attachment',
        type=str,
        help='Path to file attachment'
    )
    parser.add_argument(
        '--bulk',
        action='store_true',
        help='Enable bulk email mode (reads recipients from file)'
    )
    parser.add_argument(
        '--recipients-file',
        type=str,
        default='recipients.txt',
        help='File containing email addresses (one per line)'
    )
    
    args = parser.parse_args()
    
    # Load environment variables
    env_vars = load_env_variables()
    
    print(f"\n{'=' * 60}")
    print("EMAIL SENDER")
    print(f"{'=' * 60}")
    print(f"📧 SMTP Host: {env_vars['EMAIL_HOST']}")
    print(f"📧 SMTP Port: {env_vars['EMAIL_PORT']}")
    print(f"📧 From: {env_vars['EMAIL_ADDRESS']}")
    print(f"{'=' * 60}\n")
    
    # Check if credentials are set
    if not env_vars['EMAIL_ADDRESS'] or not env_vars['EMAIL_PASSWORD']:
        print("⚠️  Warning: EMAIL_ADDRESS and EMAIL_PASSWORD not set in .env file")
        print("Please create a .env file with your email credentials:")
        print("  EMAIL_ADDRESS=your_email@gmail.com")
        print("  EMAIL_PASSWORD=your_app_password")
        print("\nNote: For Gmail, use an App Password instead of your regular password.")
        print("Enable 2FA and generate App Password at: https://myaccount.google.com/apppasswords")
        return
    
    # Bulk email mode
    if args.bulk:
        recipients_file = Path(args.recipients_file)
        
        if not recipients_file.exists():
            print(f"❌ Error: Recipients file '{args.recipients_file}' not found")
            return
        
        # Read recipients from file
        with open(recipients_file, 'r') as f:
            recipients = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        
        if not recipients:
            print("❌ Error: No valid email addresses found in recipients file")
            return
        
        send_bulk_email(recipients, args.subject, args.body, args.html, env_vars)
    
    # Single email mode
    elif args.to:
        send_email(
            args.to,
            args.subject,
            args.body,
            args.html,
            args.attachment,
            env_vars=env_vars
        )
    
    else:
        print("⚠️  Please specify --to <email> for single email or --bulk for bulk mode")
        print("Example:")
        print("  python3 src/email_sender.py --to recipient@example.com --subject 'Hello' --body 'Test message'")
        print("  python3 src/email_sender.py --bulk --recipients-file recipients.txt")


if __name__ == "__main__":
    main()
