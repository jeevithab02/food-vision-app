from fastapi import FastAPI, UploadFile, File, Depends
from sqlalchemy.orm import Session
from model_logic import predict_food
from database import SessionLocal, FoodLog

app = FastAPI()

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@app.post("/scan")
async def scan_food(file: UploadFile = File(...), db: Session = Depends(get_db)):
    img_bytes = await file.read()
    prediction = predict_food(img_bytes)
    
    # Save to database
    new_entry = FoodLog(
        item=prediction["label"],
        calories=prediction["nutrition"]["calories"]
    )
    db.add(new_entry)
    db.commit()
    
    return prediction

@app.get("/history")
def get_history(db: Session = Depends(get_db)):
    return db.query(FoodLog).all()