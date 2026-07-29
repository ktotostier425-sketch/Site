from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Order, User
from .auth import get_current_admin
import pandas as pd
from io import BytesIO

router = APIRouter(prefix="/api/admin", tags=["Admin API"])

@router.get("/export/orders")
def export_orders(db: Session = Depends(get_db), admin_user = Depends(get_current_admin)):
    orders = db.query(Order).all()

    data = []
    for o in orders:
        items_str = ", ".join([f"{i.product.name} (x{i.quantity})" for i in o.items])
        data.append({
            "Order ID": o.id,
            "Customer": o.customer_name,
            "Phone": o.customer_phone,
            "Email": o.customer_email,
            "Total Price": o.total_price,
            "Status": o.status,
            "Date": o.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "Items": items_str
        })

    df = pd.DataFrame(data)

    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Orders')

    headers = {
        'Content-Disposition': 'attachment; filename="orders.xlsx"',
        'Content-type': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    }

    return Response(content=output.getvalue(), headers=headers)
