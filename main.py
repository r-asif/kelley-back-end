import time
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/hello")
def hello(name: str = "World"):
    # Simulate slow work
    time.sleep(2)

    return {
        "message": f"Hello, {name}!",
        "status": "success",
        "timestamp": time.time(),
        "user": {
            "name": name,
            "role": "tester",
            "active": True
        },
        "numbers": [1, 2, 3, 4, 5],
        "info": {
            "note": "This is a more complex JSON response",
            "version": "1.0.0"
        }
    }
