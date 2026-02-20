"""
API Routes for the marketing generator
"""

from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel, HttpUrl
from typing import Optional, List

from services.scraper import scrape_zillow_listing
from services.generator import generate_marketing_content
from models.listing import ListingData, MarketingKit, AgentBranding

router = APIRouter()


class GenerateRequest(BaseModel):
    """Request to generate marketing content from a listing URL"""
    url: HttpUrl
    branding: Optional[AgentBranding] = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "url": "https://www.zillow.com/homedetails/123-Main-St/12345_zpid/",
                "branding": {
                    "agent_name": "Jane Smith",
                    "phone": "(303) 555-1234",
                    "email": "jane@realty.com",
                    "brokerage": "Denver Premier Realty"
                }
            }
        }


class GenerateResponse(BaseModel):
    """Generated marketing content response"""
    success: bool
    listing: Optional[ListingData] = None
    content: Optional[MarketingKit] = None
    error: Optional[str] = None


@router.post("/generate", response_model=GenerateResponse)
async def generate_content(request: GenerateRequest):
    """
    Generate a complete marketing kit from a Zillow listing URL.
    
    Returns:
    - Social media captions (3 variations)
    - MLS-ready listing description
    - Just Listed announcement
    - Email template
    """
    try:
        # Step 1: Scrape the listing
        listing = await scrape_zillow_listing(str(request.url))
        
        if not listing:
            raise HTTPException(status_code=400, detail="Could not scrape listing data")
        
        # Step 2: Generate marketing content
        content = await generate_marketing_content(listing, request.branding)
        
        return GenerateResponse(
            success=True,
            listing=listing,
            content=content
        )
        
    except Exception as e:
        return GenerateResponse(
            success=False,
            error=str(e)
        )


@router.get("/test-scrape")
async def test_scrape(url: str):
    """Test endpoint to verify scraping works"""
    try:
        listing = await scrape_zillow_listing(url)
        return {"success": True, "listing": listing}
    except Exception as e:
        return {"success": False, "error": str(e)}


@router.get("/test-generate")
async def test_generate():
    """Test endpoint with mock data to verify AI generation works"""
    from models.listing import ListingData
    
    mock_listing = ListingData(
        address="123 Main Street, Denver, CO 80202",
        price=650000,
        bedrooms=4,
        bathrooms=3,
        sqft=2400,
        description="Beautiful updated home in the heart of Denver",
        features=["Hardwood floors", "Updated kitchen", "Mountain views", "2-car garage"],
        photos=["https://example.com/photo1.jpg"]
    )
    
    content = await generate_marketing_content(mock_listing, None)
    return {"success": True, "content": content}
