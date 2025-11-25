from delivery_app.db.models import House
from delivery_app.db.schema import HouseSchema
from delivery_app.db.database import SessionLocal
from sqlalchemy.orm import Session
from fastapi import  Depends,HTTPException,APIRouter
from typing import Optional,List
from pathlib import Path
import joblib
import pandas as pd
import numpy  as np
from sklearn.preprocessing import  StandardScaler



house_router =APIRouter(prefix='/house',tags=['House'])
BASE_DIR = Path(__file__).resolve().parent.parent.parent

model_path =BASE_DIR / 'house_price_model_job.pkl'
scaler_path =BASE_DIR /'scaler.pkl'


model = joblib.load(model_path)
scaler=joblib.load(scaler_path)

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@house_router.post('/create',response_model=HouseSchema)
async def house_create(house:HouseSchema,db:Session=Depends(get_db)):
    house_db = House(**house.dict())
    db.add(house_db)
    db.commit()
    db.refresh(house_db)
    return house_db

@house_router.get('/',response_model=List[HouseSchema])
async def house_list(db:Session = Depends(get_db)):
    return db.query(House).all()

@house_router.get('/{house_id}/',response_model=HouseSchema)
async def house_detail(house_id:int,db:Session=Depends(get_db)):
    house_db = db.query(House).filter(House.id == house_id).first()


    if house_db is  None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')
    return house_db


@house_router.delete('/product_id')
async def house_delete(house_id:int,db:
                       Session = Depends(get_db)):
    house_db = db.query(House).filter(House.id == house_id).first()


    if house_db is None:
        raise HTTPException(status_code=400,detail='мындай малымат жок')


    db.delete(house_db)
    db.commit()
    return {'message':'This House is deleted'}



model_columns =  [
    'GrLivArea',
    'YearBuilt',
    'GarageCars',
    'TotalBsmtSF',
    'OverallQual',
    'FullBath',

]
@house_router.post('/predict')
async def predict_price(house:HouseSchema,db:Session=Depends(get_db)):
    input_data = {
    'GrLivArea' :house.GrLivArea,
    'YearBuilt':house.YearBuilt,
    'GarageCars':house.GarageCars,
    'TotalBsmtSF':house.TotalBsmtSF,
    'OverallQual':house.OverallQual,
    'FullBath':house.FullBath

    }


    input_df = pd.DataFrame([input_data])
    input_df = input_df[model_columns]
    scaled_df = scaler.transform(input_df)
    predicted_price = model.predict(scaled_df)[0]
    return {'predicted_price':round(predicted_price)}