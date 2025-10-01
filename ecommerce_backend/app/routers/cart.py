from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import models, schemas, auth_utils
from app.database import get_db

router = APIRouter()

# ✅ Add item to cart
@router.post("/cart", response_model=schemas.CartItemResponse)
def add_to_cart(
    item: schemas.CartItemCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth_utils.get_current_user)
):
    db_item = models.CartItem(
        user_id=current_user.id,
        product_id=item.product_id,
        quantity=item.quantity
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# ✅ View all items in current user's cart
@router.get("/cart", response_model=list[schemas.CartItemResponse])
def get_cart_items(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth_utils.get_current_user)
):
    return db.query(models.CartItem).filter_by(user_id=current_user.id).all()

# ✅ Update quantity of a cart item
@router.put("/cart/{item_id}", response_model=schemas.CartItemResponse)
def update_cart_item(
    item_id: int,
    item: schemas.CartItemUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth_utils.get_current_user)
):
    db_item = db.query(models.CartItem).filter_by(id=item_id, user_id=current_user.id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    
    db_item.quantity = item.quantity
    db.commit()
    db.refresh(db_item)
    return db_item

# ✅ Remove item from cart
@router.delete("/cart/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cart_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth_utils.get_current_user)
):
    db_item = db.query(models.CartItem).filter_by(id=item_id, user_id=current_user.id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    
    db.delete(db_item)
    db.commit()
    return None
