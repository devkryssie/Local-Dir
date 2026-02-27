from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI("my smoothie shop")
class fruit(BaseModel):
    name: str
    price_per_piece: float
    quantity_in_stock: int
    category: str
    is_available: bool = True
class order(fruit):
    fruit_id: int
    customer_name: str
    customer_phone: str
    quantity: int
    total_price: float
    status: str
    order_date: datetime
class DataBase(self):
    self.fruit = Dict[int, fruit] = {}
    self.order = Dict[int, order] = {}
    self.fruit_id += 1
    self.order_id += 1
def add_fruits(fruit: str):
    if self.fruit_id in self.fruit:
        raise HTTPException(status_code=404, detail="fruit already exist")
    self.fruit[self.fruit_id] = fruit
    return {"message": "fruit added successfully", "data": fruit}
def get_fruit(self, fruit_id: int):
    if fruit_id in self.fruit:
        raise HTTPException(status_code=404, detail="fruit exist")
    return self.fruit[fruit_id]
def get_all_fruits(self):
    return self.fruit
def update_fruits(fruit, new_fruit):
    self.fruit[self.fruit_id] =  new_fruit
def delete_fruit 

