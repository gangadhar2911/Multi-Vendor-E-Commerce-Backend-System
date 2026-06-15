from fastapi import FastAPI
from app.routes import payment_route
from app.routes import review_route

from app.models.payment import Payment
from app.database import engine
from app.database import Base
from app.routes import order_route
from app.routes import order_route
from app.routes import payment_route
from app.routes import shipping_route

# Models
from app.models.role import Role
from app.models.user import User
from app.models.vendor import Vendor
from app.models.category import Category
from app.models.product import Product
from app.models.inventory_log import InventoryLog
from app.models.cart import Cart
from app.models.cart_item import CartItem
from app.models.wishlist import Wishlist
from app.models.review import Review
from app.routes import inventory_route
from app.routes import search_route
from app.routes import report_route
from app.routes import audit_route
from app.models.audit_log import AuditLog


# Routes
from app.routes import auth_route
from app.routes import vendor_route
from app.routes import category_route
from app.routes import product_route
from app.routes import cart_route
from app.routes import wishlist_route


# Create tables
Base.metadata.create_all(bind=engine)


# FastAPI app
app = FastAPI(
    title="Multi Vendor E-Commerce API"
)


# Auth Routes
app.include_router(
    auth_route.router
)

# Vendor Routes
app.include_router(
    vendor_route.router
)

# Category Routes
app.include_router(
    category_route.router
)

# Product Routes
app.include_router(
    product_route.router
)

# Cart Routes
app.include_router(
    cart_route.router
)

# Wishlist Routes
app.include_router(
    wishlist_route.router
)
app.include_router(
    payment_route.router
)

app.include_router(
    review_route.router
)

app.include_router(
    order_route.router
)

app.include_router(
    inventory_route.router
)

app.include_router(
    search_route.router
)

app.include_router(
    report_route.router
)

app.include_router(
    audit_route.router
)

app.include_router(order_route.router)
app.include_router(payment_route.router)
app.include_router(shipping_route.router)

@app.get("/")
def home():
    return {
        "message":
        "Multi Vendor Ecommerce API Running Successfully"
    }