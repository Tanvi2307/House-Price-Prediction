from pydantic import BaseModel, Field
from typing import Annotated

# Pydantic input validation
class HouseInput(BaseModel):
    
    MedInc: Annotated[float, Field(gt=0, description="Median income in block group")]
    HouseAge: Annotated[float, Field(..., ge=0, description="House age")]
    AveRooms: Annotated[float, Field(..., gt=0, description="Average number of rooms")]
    AveBedrms: Annotated[float, Field(gt=0, description="Average number of bedrooms")]
    Population: Annotated[float, Field(ge=0, description="Population in the block group")]
    AveOccup: Annotated[float, Field(gt=0, description="Average occupancy")]
    Latitude: Annotated[float, Field(ge=-90, le=90)]
    Longitude: Annotated[float, Field(ge=-180, le=180)]
    
class PredictionResponse(BaseModel):
    predicted_price: float