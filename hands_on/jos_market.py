from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, List
app = FastAPI()
class VendorCreate(BaseModel):
    id:int
    name: str
    market_location: str
    phone: str
    created_at:datetime
class ProduceCreate(BaseModel):
    vendor_id:int
    name: str
    quantity_kg: float
    price_per_kg: float
    category: str
    is_available: bool 
class OrderCreate(BaseModel):
    produce_id: int
    buyer_name: str
    buyer_phone: str
    quantity_kg: float
    delivery_area: str
    order_date: datetime = datetime.utcnow()
    status: str = "pending"
class Database(BaseModel):
    def __init__(self):
        self.vendors:Dict[int,VendorCreate] = {}
        self.vendors:Dict[int,ProduceCreate] = {}
        self.vendors:Dict[int,OrderCreate] = {} 
        self.vendor_id = 1
        self.produce_id = 1
        self.order_id = 1
    def add_vendor(self, vendor:VendorCreate):
        
        self.vendors[self.vendor_id] = vendor
        self.vendor_id += 1
        
    def get_all_vendors(self):
        return self.vendors
    def get_vendors(self, vendor_id: int):
        if vendor_id not in self.vendors:
            raise HTTPException(status_code=404, detail="vendor not found")
        return self.vendors[vendor_id]
    def update_vendor(self, vendor_id: int, new_vendor: VendorCreate):
        if vendor_id not in self.vendors:
            raise HTTPException(status_code=404, detail="vendor not found")
        self.vendors[vendor_id] = new_vendor
    def delete_vendor(self, vendor_id:int):
        if vendor_id not in self.vendors:
            raise HTTPException(status_code=404, detail="vendor not found")
        del self.vendors[vendor_id]
        delete = []
        for i, prod in self.produce.items():
            if prod.vendor_id  == vendor_id:
                delete.append(i)
        for i in delete:
            del self.produce[i]
    def add_produce(self, produce: ProduceCreate):
        if produce.vendor_id  not in self.vendors:
            raise HTTPException(status_code=404, detail="vendor not found")
        self.produce[self.produce_id] = produce
        self.produce_id += 1
    def get_all_produce(
         category: str = None,
         vendor_id: int = None,
         market_location: str = None,
         max_price: float = None,
         available_only: bool =  False,
         search: str = None):
         result = [] 
         for p in self.produce:
             result.append(p)
         if category:
             filtered = []
             for p in result:
                 if p.category == category:
                     filtered.append(p)
             result = filtered
         if vendor_id:
             filtered = []
             for p in result:
                 if p.vendor_id == vendor_id:
                     filtered.append(p)
             result = filtered
         if market_location:
             filtered = []
             for p in result:
                 for v in vendors:
                     if v.id == p.vendor_id and v.market_location == market_location:
                         filtered.append(p)
                 result = filtered
         if max_price:
             filtered = []
             for p in result:
                 if p.price_per_kg <= max_price:
                     filtered.append(p)
             result = filtered
         if search:
             filtered = []
             for p in result:
                 if search.lower() in p.name.lower():
                     filtered.append(p)
             result = filtered
        
    def add_order(self, order: OrderCreate):
        if order.produce_id not in self.produce:
            raise HTTPException(status_code="404", details="produce not found")
        selected = self.produce[order.produce_id]
        if order.quantity_kg > selected.quantity_kg:
            raise HTTPException(status_code=400, detail="not enough stock")
        selected.quantity_kg -= order_quantity_kg
        if selected.quantity_kg == 0:
            selected.is_available = False
        self.orders[self.order_id] = order
        self.order_id += 1
    def get_all_orders(self):
        return self.orders
db = Database()
@app.get("/")
def index():
    return {
    "message":"Welcome To Our Market Place"
    }
@app.post("/add_vendors")    
def add_vendor(vendor:VendorCreate):
    db.add_vendor(vendor)
    return {
         "message": "vendor created successfully", "data": vendor}
@app.get("/get_vendors")
def get_vendors():
    return {"message": "vendors retrieved successfully", "data": db.get_all_vendors()}
@app.get("get_vendor")
def get_vendor(vendor_id: int):
    vendor = db.get_vendor(vendor_id)
    vendor_produce = []
    for i, prod in db.produce.items():
        if prod.vendor_id == vendor_id:
            vendor_produce.append(prod)
    return {"vendor": vendor, "produce": vendor_produce}
@app.put("/update_vendor")
def update_vendor(vendor_id:int, new_vendor:VendorCreate):
    db.update_vendor(vendor_id, new_vendor)
    return {
        "success": True,
        "data": new_vendor,
        "message": "vendor updated successfully"}
@app.delete("/remove_vendor")
def remove_vendor(vendor_id: int):
    db.delete_vendor(vendor_id)
    return {"message": "vendor and their produce removed successfully"}
@app.post("/add_produce")
def add_produce(produce: ProduceCreate):
    db.add_produce(produce)
    return {"message": "produce added successfully", "data": produce}
@app.get("/get_produce")
def get_produce(category: str=None, vendor_id:int=None, market_location:str=None, max_price:float=None, available_only:bool=None):
    produce = db.get_all_produce(category, vendor_id, market_location, max_price, available_only)
    return {"message": "produce retrieved successfully", "data": produce}
@app.post("/add_order")
def add_order(order: OrderCreate):
    db.add_order(order)
    return {"message": "order placed successfully", "data": order}
@app.get("/get_orders")
def get_orders():
    return {"message": "orders retrieved successfully", "data": db.get_all_orders()}
