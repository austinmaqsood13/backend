from pydantic import BaseModel

# Base shared schema
class CartItemBase(BaseModel):
    product_id: int
    quantity: int

# Used for creating a cart item
class CartItemCreate(CartItemBase):
    pass

# Used for updating quantity in the cart
class CartItemUpdate(BaseModel):
    quantity: int

# Response schema
class CartItemResponse(CartItemBase):
    id: int

    class Config:
        orm_mode = True
