"""FastAPI application with basic arithmetic and system info endpoints."""

import socket
import platform
from fastapi import FastAPI, Query, HTTPException, Header


app = FastAPI()


def get_local_ip() -> str:
    """Get the IP address of the network interface connected to the internet."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"


@app.get("/")
def root() -> dict:
    """Root endpoint returning a welcome message."""
    return {"message": "it works !"}


@app.get("/addition")
def addition(
    a: int = Query(..., description="First number"),
    b: int = Query(..., description="Second number"),
) -> dict:
    """Return the sum of two numbers."""
    return {"result a+b=": a + b, "developer": "Dev1"}


@app.get("/greeting")
def greeting(name: str = Query(..., description="Name to greet")) -> dict:
    """Return a personalized greeting with system info."""
    return {
        "message": f"Hello, {name}",
        "developer": "Dev2",
        "hostname": platform.node(),
        "IP": get_local_ip(),
    }


@app.post("/multiply")
def multiply(
    a: int = Query(..., description="First number"),
    b: int = Query(..., description="Second number"),
) -> dict:
    """Return the product of two numbers."""
    return {"result a*b=": a * b, "developer": "Dev3"}


@app.post("/divide")
def divide(
    a: int = Query(..., description="First number"),
    b: int = Query(..., description="Second number"),
) -> dict:
    """Return the division of two numbers, handling division by zero."""
    if b == 0:
        return {"error": "Division by zero is not allowed", "developer": "Dev4"}
    return {"result a/b=": a / b, "developer": "Dev4"}


@app.post("/substract")
def substract(
    a: int = Query(..., description="First number"),
    b: int = Query(..., description="Second number"),
) -> dict:
    """Return the difference of two numbers."""
    return {"result a-b=": a - b, "developer": "Dev4"}


@app.delete("/remove/{item_id}")
def remove(item_id: int) -> dict:
    """Remove an item by its ID."""
    return {"message": f"Item {item_id} removed", "developer": "Dev5"}


@app.put("/update/{item_id}")
def update(item_id: int) -> dict:
    """Update an item by its ID."""
    return {"message": f"Item {item_id} updated", "developer": "Dev5"}

@app.get("/secure")
async def secure_endpoint(api_key: str = Header(...)):
    if api_key != "mysecretkey":
        raise HTTPException(status_code=401, detail="Unauthorized")
    return {"message": "Welcome to the secure endpoint!"}
