from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import interactions, chat, hcps
from database import engine, Base

app = FastAPI(title="HCP CRM - AI-First Log Interaction System")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables
Base.metadata.create_all(bind=engine)

# Include routers
app.include_router(interactions.router, prefix="/api/interactions", tags=["interactions"])
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(hcps.router, prefix="/api/hcps", tags=["hcps"])

@app.get("/")
def read_root():
    return {"message": "HCP CRM API - AI-First Log Interaction System"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
