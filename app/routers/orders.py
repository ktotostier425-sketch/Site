from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Order, OrderItem, Product
from ..schemas import OrderCreate, OrderResponse
from .auth import get_current_user
import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter(prefix="/orders", tags=["Orders"])

def send_email_notification(order: Order, items: list):
    sender_email = os.getenv("SMTP_USER")
    sender_password = os.getenv("SMTP_PASS")
    smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    smtp_port = int(os.getenv("SMTP_PORT", 465))
    receiver_email = "ktotostier425@gmail.com"

    if not sender_email or not sender_password:
        print("SMTP credentials not set. Cannot send email.")
        return

    msg = EmailMessage()
    msg["Subject"] = f"New Order #{order.id} from {order.customer_name}"
    msg["From"] = sender_email
    msg["To"] = receiver_email

    items_text = "\n".join([f"- {i.product.name} (x{i.quantity}) - ${i.price_at_purchase * i.quantity:.2f}" for i in items])

    content = f"""
    New Order Received!

    Order ID: {order.id}
    Customer: {order.customer_name}
    Phone: {order.customer_phone}
    Email: {order.customer_email}

    Items:
    {items_text}

    Total Price: ${order.total_price:.2f}
    """

    msg.set_content(content)

    try:
        # Use SSL for port 465, STARTTLS for 587
        if smtp_port == 465:
            with smtplib.SMTP_SSL(smtp_host, smtp_port) as server:
                server.login(sender_email, sender_password)
                server.send_message(msg)
        else:
            with smtplib.SMTP(smtp_host, smtp_port) as server:
                server.starttls()
                server.login(sender_email, sender_password)
                server.send_message(msg)
        print("Email sent successfully")
    except Exception as e:
        print(f"Failed to send email: {e}")

@router.post("/", response_model=OrderResponse)
def create_order(order: OrderCreate, background_tasks: BackgroundTasks, db: Session = Depends(get_db), user = Depends(get_current_user)):
    total_price = 0
    new_order = Order(
        customer_name=order.customer_name,
        customer_phone=order.customer_phone,
        customer_email=order.customer_email,
        user_id=user.id if user else None
    )
    db.add(new_order)
    db.flush() # get new_order.id

    order_items = []
    for item in order.items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        if not product:
            raise HTTPException(status_code=400, detail=f"Product ID {item.product_id} not found")

        price = product.price
        total_price += price * item.quantity

        order_item = OrderItem(
            order_id=new_order.id,
            product_id=product.id,
            quantity=item.quantity,
            price_at_purchase=price
        )
        db.add(order_item)
        order_items.append(order_item)

    new_order.total_price = total_price
    db.commit()
    db.refresh(new_order)

    # send email async
    background_tasks.add_task(send_email_notification, new_order, order_items)

    return new_order
