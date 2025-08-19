from fastapi import APIRouter
from app.schema import ItemCreate, ItemRead, ItemUpdate
from app.models import Product
from sqlalchemy.orm import Session
from fastapi import Depends
from app.database import get_db
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.encoders import jsonable_encoder




router = APIRouter()

@router.post("/items/", response_model=ItemCreate, status_code=status.HTTP_201_CREATED)
def post_item(item: ItemCreate, db: Session = Depends(get_db)):
    db_item= db.query(Product).filter(Product.name == item.name).first() 
    if db_item:
        return {"message": "Item already exists"}
    new_item = Product(name=item.name, 
                       description=item.description, 
                       price=item.price, 
                       brand=item.brand)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

@router.get("/items/{id_item}", response_model=ItemRead, status_code=status.HTTP_200_OK)
def get_items(id_item: str, db: Session = Depends(get_db)):
    db_item = db.get(Product, id_item)
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item

@router.get("/items/", response_model=list[ItemRead], status_code=status.HTTP_200_OK)
def get_all_items(db: Session = Depends(get_db)):
    items = db.query(Product).all()
    return items

# @router.get("/items/{name}", response_model=ItemRead, status_code=status.HTTP_200_OK)
# def get_item_name(name: str, db: Session = Depends(get_db)):
#     db_item = db.query(Product).filter(Product.name == name).first()
#     if not db_item:
#         raise HTTPException(status_code=404, detail="Item not found")
#     return db_item

@router.put("/items/{id_item}", response_model=ItemRead, status_code=status.HTTP_200_OK)
def update_item(id_item: str, item: ItemCreate, db: Session = Depends(get_db)):
    db_item = db.get(Product, id_item)
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    db_item.name = item.name
    db_item.description = item.description
    db_item.price = item.price
    db_item.brand = item.brand
    db.commit()
    db.refresh(db_item)
    return db_item


@router.delete("/items/{id_item}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(id_item: str, db: Session = Depends(get_db)):
    db_item = db.get(Product, id_item)
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(db_item)
    db.commit()
    return {"message": "Item deleted successfully"}


@router.patch("/items/{id_item}", response_model=ItemRead, status_code=status.HTTP_200_OK)
def update_item(
    id_item: int,
    item: ItemUpdate,
    db: Session = Depends(get_db)
):
    # Busca o item no banco
    db_item = db.query(Product).filter(Product.id == id_item).first()
    if not db_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {id_item} not found"
        )
    
    # Obtém apenas os campos que foram enviados na requisição
    update_data = item.model_dump(exclude_unset=True)
    
    # Atualiza apenas os campos recebidos
    for field, value in update_data.items():
        setattr(db_item, field, value)
    
    db.commit()
    db.refresh(db_item)
    
    # Retorna o item atualizado conforme o schema de leitura
    return ItemRead.model_validate(db_item)