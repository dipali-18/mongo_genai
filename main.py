from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os
from dotenv import load_dotenv

load_dotenv()
MONGO_URL = os.getenv("MONGO_URL")
client = AsyncIOMotorClient(MONGO_URL)
db = client['genaidb']
demo_data = db['geanai-demodb']

app = FastAPI()

class demo_project(BaseModel):
    id:int
    name:str
    phone: int
    city: str
    course: str

@app.post("/demo/insert")
async def insert_data(data: demo_project):
    result = await demo_data.insert_one(data.dict())
    return str(result.inserted_id)

def helper_removeunderscore_fromid(doc):
    doc['id'] = str(doc["_id"])
    del doc["_id"]
    return doc

@app.post("/demo/get-data")
async def get_demo_data():
    item = []
    cursor = demo_data.find({})
    async for document in cursor:
        item.append(helper_removeunderscore_fromid(document))
    return item

