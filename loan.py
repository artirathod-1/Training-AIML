from fastapi import FastAPI
from pymongo import MongoClient
from bson import ObjectId

app = FastAPI()
client = MongoClient("mongodb://localhost:27017/")
collection = client["firstdb"]["firstcollection"]

@app.get("/users/{user_id}")
def get_user(user_id: str):
    user = collection.find_one({"_id": ObjectId(user_id)})
    
    if user:
        user["_id"] = str(user["_id"])
        return user
    return {"error": "User not found"}


@app.put("/users/{user_id}")
def update_user(user_id: str, payload: dict):
    result = collection.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": payload}
    )
    if result.matched_count == 0:
        return {"error": "User not found"}
    return {"status": "updated", "user_id": user_id}

@app.delete("/users/{user_id}")
def delete_user(user_id: str):
    result = collection.delete_one({"_id": ObjectId(user_id)})
    if result.deleted_count == 0:
        return {"error": "User not found"}
    return {"status": "deleted", "_id": user_id}