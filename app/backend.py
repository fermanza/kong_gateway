from fastapi import FastAPI, Depends, Header, HTTPException
from app.models import ColaRequest, ColorRequest, SexoRequest
from app.dependencies import verify_token

app = FastAPI()

# In-memory store
corgi_data = {
    "cola": None,
    "color": None,
    "sexo": None
}

# GET endpoints
@app.get("/corgis/cola")
def get_cola(token: str = Depends(verify_token)):
    return {"cola": corgi_data["cola"] or "desconocido"}

@app.get("/corgis/color")
def get_color(token: str = Depends(verify_token)):
    return {"color": corgi_data["color"] or "desconocido"}

@app.get("/corgis/sexo")
def get_sexo(token: str = Depends(verify_token)):
    return {"sexo": corgi_data["sexo"] or "desconocido"}

# POST (create)
@app.post("/corgis/cola")
def create_cola(data: ColaRequest, token: str = Depends(verify_token)):
    corgi_data["cola"] = data.cola
    return {"created_cola": data.cola}

@app.post("/corgis/color")
def create_color(data: ColorRequest, token: str = Depends(verify_token)):
    corgi_data["color"] = data.color
    return {"created_color": data.color}

@app.post("/corgis/sexo")
def create_sexo(data: SexoRequest, token: str = Depends(verify_token)):
    corgi_data["sexo"] = data.sexo
    return {"created_sexo": data.sexo}

# PUT (update)
@app.put("/corgis/cola")
def update_cola(data: ColaRequest, token: str = Depends(verify_token)):
    corgi_data["cola"] = data.cola
    return {"updated_cola": data.cola}

@app.put("/corgis/color")
def update_color(data: ColorRequest, token: str = Depends(verify_token)):
    corgi_data["color"] = data.color
    return {"updated_color": data.color}

@app.put("/corgis/sexo")
def update_sexo(data: SexoRequest, token: str = Depends(verify_token)):
    corgi_data["sexo"] = data.sexo
    return {"updated_sexo": data.sexo}

# DELETE
@app.delete("/corgis/cola")
def delete_cola(token: str = Depends(verify_token)):
    corgi_data["cola"] = None
    return {"deleted": "cola"}

@app.delete("/corgis/color")
def delete_color(token: str = Depends(verify_token)):
    corgi_data["color"] = None
    return {"deleted": "color"}

@app.delete("/corgis/sexo")
def delete_sexo(token: str = Depends(verify_token)):
    corgi_data["sexo"] = None
    return {"deleted": "sexo"}