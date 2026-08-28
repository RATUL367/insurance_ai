import os
from email.message import EmailMessage
import aiosmtplib
from dotenv import load_dotenv

load_dotenv()

import os
from email.message import EmailMessage

import aiosmtplib
from dotenv import load_dotenv

load_dotenv()


async def send_order_email(
    to: str,
    order_id: int,
):
    message = EmailMessage()

    from_name = os.getenv("MAIL_FROM_NAME", "GSTSOF")
    from_address = os.getenv("MAIL_FROM_ADDRESS", "no-reply@gstsof.com")

    message["From"] = f"{from_name} <{from_address}>"
    message["To"] = to
    message["Subject"] = f"Order #{order_id} Created Successfully"

    message.set_content(
        f"""
Hello,

Your order has been created successfully.

Order ID: #{order_id}

Thank you for your order.

Regards,
{from_name}
"""
    )

    await aiosmtplib.send(
        message,
        hostname=os.getenv("MAIL_HOST", "localhost"),
        port=int(os.getenv("MAIL_PORT", "1025")),
        username=os.getenv("MAIL_USERNAME") or None,
        password=os.getenv("MAIL_PASSWORD") or None,
        start_tls=False,
    )


async def send_order_email_100_times(to: str, order_id: int):
    for _ in range(100):
        await send_order_email(to, order_id)
