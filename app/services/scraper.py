"""
Zillow/Redfin listing scraper using Playwright
"""

import asyncio
import re
import json
from typing import Optional
from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeout
from bs4 import BeautifulSoup

from models.listing import ListingData


async def scrape_zillow_listing(url: str) -> Optional[ListingData]:
    """
    Scrape listing data from a Zillow URL using Playwright.
    
    Playwright handles JavaScript rendering and helps bypass basic bot detection.
    """
    
    # Validate it's a Zillow URL
    if "zillow.com" not in url:
        raise ValueError("Currently only Zillow URLs are supported")
    
    async with async_playwright() as p:
        # Use Firefox (less fingerprinted than Chromium)
        browser = await p.firefox.launch(headless=True)
        
        # Create context with realistic viewport and user agent
        context = await browser.new_context(
            viewport={"width": 1920, "height": 1080},
            user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        
        page = await context.new_page()
        
        try:
            # Navigate to listing page
            await page.goto(url, wait_until="domcontentloaded", timeout=30000)
            
            # Wait for content to load
            await page.wait_for_timeout(2000)
            
            # Get page content
            html = await page.content()
            
            # Parse with BeautifulSoup
            soup = BeautifulSoup(html, 'html.parser')
            
            # Extract data from Zillow's structure
            listing = extract_zillow_data(soup, url)
            
            return listing
            
        except PlaywrightTimeout:
            raise Exception("Timeout loading page - Zillow may be blocking requests")
        except Exception as e:
            raise Exception(f"Scraping failed: {str(e)}")
        finally:
            await browser.close()


def extract_zillow_data(soup: BeautifulSoup, url: str) -> ListingData:
    """
    Extract listing data from Zillow's HTML structure.
    
    Note: Zillow's HTML structure changes frequently. This may need updates.
    """
    
    # Try to find JSON-LD structured data first (most reliable)
    json_ld = soup.find('script', type='application/ld+json')
    if json_ld:
        try:
            data = json.loads(json_ld.string)
            if isinstance(data, list):
                data = data[0]
            
            # Extract from structured data if it's a RealEstateListing
            if data.get('@type') in ['RealEstateListing', 'Product', 'SingleFamilyResidence']:
                return ListingData(
                    address=data.get('address', {}).get('streetAddress', '') or extract_address_fallback(soup),
                    price=extract_price(data.get('offers', {}).get('price')),
                    description=data.get('description'),
                    photos=extract_photos(soup),
                    source_url=url
                )
        except json.JSONDecodeError:
            pass
    
    # Fallback to HTML parsing
    return ListingData(
        address=extract_address_fallback(soup),
        price=extract_price_fallback(soup),
        bedrooms=extract_beds_fallback(soup),
        bathrooms=extract_baths_fallback(soup),
        sqft=extract_sqft_fallback(soup),
        description=extract_description_fallback(soup),
        features=extract_features_fallback(soup),
        photos=extract_photos(soup),
        source_url=url
    )


def extract_address_fallback(soup: BeautifulSoup) -> str:
    """Extract address from various possible locations"""
    # Try common Zillow address selectors
    selectors = [
        'h1[data-testid="bdp-property-address"]',
        'h1.Text-c11n-8-99-3__sc-aiai24-0',
        '[data-testid="street-address"]',
        '.summary-container h1'
    ]
    
    for selector in selectors:
        element = soup.select_one(selector)
        if element:
            return element.get_text(strip=True)
    
    return "Address not found"


def extract_price_fallback(soup: BeautifulSoup) -> Optional[int]:
    """Extract price from HTML"""
    selectors = [
        '[data-testid="price"]',
        'span[data-testid="price"]',
        '.summary-container .Text-c11n-8-99-3__sc-aiai24-0'
    ]
    
    for selector in selectors:
        element = soup.select_one(selector)
        if element:
            return extract_price(element.get_text())
    
    return None


def extract_price(price_text) -> Optional[int]:
    """Parse price from text like '$650,000' to integer"""
    if not price_text:
        return None
    
    if isinstance(price_text, (int, float)):
        return int(price_text)
    
    # Remove non-numeric characters except digits
    numbers = re.sub(r'[^\d]', '', str(price_text))
    return int(numbers) if numbers else None


def extract_beds_fallback(soup: BeautifulSoup) -> Optional[int]:
    """Extract bedroom count"""
    bed_pattern = re.compile(r'(\d+)\s*(?:bd|bed|bedroom)', re.IGNORECASE)
    text = soup.get_text()
    match = bed_pattern.search(text)
    return int(match.group(1)) if match else None


def extract_baths_fallback(soup: BeautifulSoup) -> Optional[float]:
    """Extract bathroom count"""
    bath_pattern = re.compile(r'(\d+\.?\d*)\s*(?:ba|bath|bathroom)', re.IGNORECASE)
    text = soup.get_text()
    match = bath_pattern.search(text)
    return float(match.group(1)) if match else None


def extract_sqft_fallback(soup: BeautifulSoup) -> Optional[int]:
    """Extract square footage"""
    sqft_pattern = re.compile(r'([\d,]+)\s*(?:sq\s*ft|sqft|square\s*feet)', re.IGNORECASE)
    text = soup.get_text()
    match = sqft_pattern.search(text)
    if match:
        return int(match.group(1).replace(',', ''))
    return None


def extract_description_fallback(soup: BeautifulSoup) -> Optional[str]:
    """Extract listing description"""
    selectors = [
        '[data-testid="description"]',
        '.Text-c11n-8-99-3__sc-aiai24-0.hrfydd'
    ]
    
    for selector in selectors:
        element = soup.select_one(selector)
        if element:
            return element.get_text(strip=True)
    
    return None


def extract_features_fallback(soup: BeautifulSoup) -> list:
    """Extract property features"""
    features = []
    
    # Look for feature list items
    feature_elements = soup.select('[data-testid="fact-list"] li, .fact-list li')
    for el in feature_elements:
        text = el.get_text(strip=True)
        if text and len(text) < 100:  # Skip overly long text
            features.append(text)
    
    return features[:10]  # Limit to 10 features


def extract_photos(soup: BeautifulSoup) -> list:
    """Extract photo URLs from the listing"""
    photos = []
    
    # Look for image elements in the gallery
    img_elements = soup.select('picture img, [data-testid="media-stream"] img')
    
    for img in img_elements:
        src = img.get('src') or img.get('data-src')
        if src and 'zillow' in src and src not in photos:
            photos.append(src)
    
    return photos[:10]  # Limit to 10 photos
