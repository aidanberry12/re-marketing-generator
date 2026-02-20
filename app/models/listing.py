"""
Data models for listings and generated content
"""

from pydantic import BaseModel
from typing import Optional, List


class ListingData(BaseModel):
    """Scraped listing data from Zillow/Redfin"""
    address: str
    price: Optional[int] = None
    bedrooms: Optional[int] = None
    bathrooms: Optional[float] = None
    sqft: Optional[int] = None
    description: Optional[str] = None
    features: List[str] = []
    photos: List[str] = []
    year_built: Optional[int] = None
    lot_size: Optional[str] = None
    property_type: Optional[str] = None
    
    # Raw URL for reference
    source_url: Optional[str] = None


class AgentBranding(BaseModel):
    """Agent branding info to include in generated content"""
    agent_name: str
    phone: Optional[str] = None
    email: Optional[str] = None
    brokerage: Optional[str] = None
    website: Optional[str] = None
    tagline: Optional[str] = None


class SocialCaption(BaseModel):
    """A single social media caption"""
    platform: str  # instagram, facebook, linkedin
    caption: str
    hashtags: List[str] = []
    call_to_action: Optional[str] = None


class MarketingKit(BaseModel):
    """Complete marketing content package"""
    
    # Social media content
    social_captions: List[SocialCaption] = []
    
    # Listing description (MLS-ready)
    listing_description: Optional[str] = None
    
    # Just Listed announcement
    just_listed_post: Optional[str] = None
    
    # Email template
    email_subject: Optional[str] = None
    email_body: Optional[str] = None
    
    # Metadata
    generated_at: Optional[str] = None
