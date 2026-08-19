from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from middleware.Rbac_middleware import RBACMiddleware, ROUTE_PERMISSIONS

app = FastAPI(title="FlashMove Logistics API")

app.add_middleware(RBACMiddleware, permissions=ROUTE_PERMISSIONS)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://driver.flashmove.io",
        "https://hub.flashmove.io",
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH"],
    allow_headers=["Content-Type", "X-Role-Identity"],
)


@app.post("/api/v1/orders/assign")
async def assign_order():
    return {"message": "Order assigned to driver successfully"}


@app.patch("/api/v1/orders/status")
async def update_order_status():
    return {"message": "Order status updated successfully"}


@app.get("/api/v1/orders/track")
async def track_order():
    return {"message": "Order tracking info retrieved successfully"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)