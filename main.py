from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from db import supabase
from auth import get_current_user

app = FastAPI()

# --------------------
# CORS (local dev)
# --------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",   # React
        "http://127.0.0.1:8000",   # FastAPI docs
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------
# Models
# --------------------
class InventoryCreate(BaseModel):
    name: str
    stock: int

# --------------------
# Routes
# --------------------

@app.get("/")
def health_check():
    return {"status": "ok"}

@app.get("/inventory")
def get_inventory(user=Depends(get_current_user)):
    # Bind JWT to PostgREST (CRITICAL)
    supabase.postgrest.auth(user["access_token"])

    response = (
        supabase
        .table("inventory")
        .select("*")
        .execute()
    )

    return response.data

@app.post("/inventory")
def create_inventory(
    item: InventoryCreate,
    user=Depends(get_current_user)
):
    # Bind JWT to PostgREST
    supabase.postgrest.auth(user["access_token"])

    try:
        response = (
            supabase
            .table("inventory")
            .insert({
                "name": item.name,
                "stock": item.stock
            })
            .execute()
        )
        return response.data

    except APIError as e:
        # RLS violation → Forbidden
        raise HTTPException(
            status_code=403,
            detail="You do not have permission to create inventory items"
        )
        
@app.get("/inventory/demand")
def get_inventory_demand(user=Depends(get_current_user)):
    supabase.postgrest.auth(user["access_token"])

    response = (
        supabase
        .from_("inventory_demand_view")
        .select("*")
        .execute()
    )

    return response.data


@app.get("/alerts")
def get_alerts(user=Depends(get_current_user)):
    supabase.postgrest.auth(user["access_token"])

    response = (
        supabase
        .from_("inventory_alert_candidates")
        .select("*")
        .execute()
    )

    return response.data
