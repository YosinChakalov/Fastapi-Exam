from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from queries import *

app = FastAPI(title="Users and Products CRUD", descriptionription="API CRUD", version="1.0.0")

class UserCreate(BaseModel):
    username:str
    email:str
    password:str

class UserResponse(BaseModel):
    id:int
    username:str
    email:str
    password:str


@app.get("/user/{user_id}",response_model=dict,summary="Type the ID of the user that you want to see")
async def get_user(user_id:int):
    user = await get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404,detail="User not found!")
    return user




@app.post("/create_user",response_model=UserResponse,summary="Create user")
async def create_users(user:UserCreate):
    user_id = await create_user(user.username,user.email,user.password)
    return UserResponse(id=user_id,username=user.username,email=user.email,password=user.password)




@app.get('/list_users',response_model=list[dict],summary="All users")
async def list_users():
    users = await get_users()
    return users





@app.put("/user_update/{user_id}", response_model=UserResponse, summary="Update user")
async def update_user(user_id: int, user: UserCreate):
    updated_user = await update_user(user_id, user.username, user.email,user.password)
    return updated_user



@app.delete("/user_delete/{user_id}", summary="Delete user by ID")
async def delete_user(user_id: int):
    result = await delete_user(user_id)
    return result


class ProductCreate(BaseModel):
    name: str
    description: str
    price: int
    user_id: int


class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    price: int
    user_id: int



@app.get("/product/{product_id}", response_model=dict, summary="Type the ID of a product that you want to see")
async def get_product_detail(product_id: int):
    product = await get_product_by_id(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.post("/create_product", response_model=ProductResponse, summary="Create product")
async def create_product(product: ProductCreate):
    product_id = await create_product(product.name, product.description, product.price, product.user_id)
    return ProductResponse(
        id=product_id,
        name=product.name,
        description=product.description,
        price=product.price,
        user_id=product.user_id
    )


@app.get('/list_products', response_model=list[dict], summary="All products")
async def list_products():
    products = await get_product()
    return products


@app.put("/product_update/{product_id}", response_model=ProductResponse, summary="Update product")
async def update_product(product_id: int, product: ProductCreate):
    updated_product = await update_product(
        product_id,
        product.name,
        product.description,
        product.price,
        product.user_id
    )
    return updated_product


@app.delete("/product_delete/{product_id}", summary="Delete product by ID")
async def delete_product(product_id: int):
    result = await delete_product(product_id)
    return result