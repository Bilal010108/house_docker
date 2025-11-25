from typing import Optional
from delivery_app.db.models import StatusChoices
from pydantic import BaseModel
from datetime import datetime


class UserProfileSchema(BaseModel):
    id:int
    first_name:str
    last_name:str
    username:str
    password:str
    phone_number:Optional[str]
    profile_image:Optional[str]
    age:Optional[int]
    status:StatusChoices
    date_register:datetime

class HouseSchema(BaseModel):
    GrLivArea:int
    YearBuilt:int
    GarageCars:int
    TotalBsmtSF:int
    FullBath:int
    OverallQual:int
    Neighborhood:Optional[str]
    price:Optional[int]




