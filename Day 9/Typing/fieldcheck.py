from pydantic import BaseModel, EmailStr, Field

class Product(BaseModel):
    title: str = Field(min_length=3, max_length=50)
    price: float = Field(gt=0, description="Must be greater than zero")
    contact_email: EmailStr

item = Product(
    title="Laptop",
    price=99.56,
    contact_email="sales@example.com"
)

print(item)