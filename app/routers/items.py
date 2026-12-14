@router.delete("/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
  item = db.query(Item).filter(Item.id == item_id).first()
  if not item:
    raise HTTPException(status_code=404, detail="Позиция не найдена")
  db.delete(item)
  db.commit()
  return {"deleted": True, "id": item_id}