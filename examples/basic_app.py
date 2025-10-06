from flashapi import FlashAPI, get, post, JSONResponse
from flashapi.middleware import CORSMiddleware, TimingMiddleware

app = FlashAPI()

# Add middleware
app.add_middleware(CORSMiddleware, allow_origins=["*"])
app.add_middleware(TimingMiddleware)

@app.get("/")
async def hello():
    return {"message": "Welcome to FlashAPI!"}

@app.get("/users/{user_id:int}")
async def get_user(request, user_id: int):
    return {"user_id": user_id, "name": f"User {user_id}"}

@app.post("/users")
async def create_user(request):
    data = await request.json()
    return {"created": data, "id": 1}

@app.get("/stats")
async def get_stats(request):
    return app.get_stats()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)