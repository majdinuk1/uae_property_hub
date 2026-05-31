from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
from pydantic import BaseModel
import random

app = FastAPI(title="UAE Property Hub API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Property(BaseModel):
    id: int
    title: str
    price: int
    location: str
    bedrooms: int
    bathrooms: int
    area_sqft: int
    type: str # "rent" or "buy"
    image_url: str
    agent: str

# Generate realistic mock data
LOCATIONS = ["Dubai Marina", "Downtown Dubai", "Jumeirah Village Circle (JVC)", "Business Bay", "Palm Jumeirah", "Jumeirah Lake Towers (JLT)"]
AGENTS = ["BetterHomes", "fam Properties", "Allsopp & Allsopp", "Driven Properties", "Provident Real Estate"]

mock_properties = []
for i in range(1, 101):
    ptype = random.choice(["rent", "buy"])
    loc = random.choice(LOCATIONS)
    beds = random.randint(0, 5)
    baths = beds + random.randint(1, 2) if beds > 0 else 1
    area = random.randint(400, 5000)
    
    if ptype == "rent":
        price = random.randint(40000, 300000)
    else:
        price = random.randint(500000, 10000000)
        
    mock_properties.append(Property(
        id=i,
        title=f"{'Luxury ' if price > 150000 else 'Spacious '}{beds}BHK in {loc}",
        price=price,
        location=loc,
        bedrooms=beds,
        bathrooms=baths,
        area_sqft=area,
        type=ptype,
        image_url=f"https://picsum.photos/seed/prop{i}/600/400",
        agent=random.choice(AGENTS)
    ))

@app.get("/properties", response_model=List[Property])
def get_properties(
    type: Optional[str] = None,
    location: Optional[str] = None,
    min_price: Optional[int] = None,
    max_price: Optional[int] = None,
    bedrooms: Optional[int] = None
):
    results = mock_properties
    
    if type:
        results = [p for p in results if p.type == type]
    if location:
        results = [p for p in results if location.lower() in p.location.lower()]
    if min_price is not None:
        results = [p for p in results if p.price >= min_price]
    if max_price is not None:
        results = [p for p in results if p.price <= max_price]
    if bedrooms is not None:
        results = [p for p in results if p.bedrooms == bedrooms]
        
    return results

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
