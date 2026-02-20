"""
AI-powered marketing content generator
"""

import os
from datetime import datetime
from typing import Optional
from openai import AsyncOpenAI

from models.listing import ListingData, MarketingKit, SocialCaption, AgentBranding


# Initialize OpenAI client
client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))


async def generate_marketing_content(
    listing: ListingData, 
    branding: Optional[AgentBranding] = None
) -> MarketingKit:
    """
    Generate a complete marketing kit from listing data.
    """
    
    # Build context about the listing
    listing_context = build_listing_context(listing)
    branding_context = build_branding_context(branding) if branding else ""
    
    # Generate all content in parallel for speed
    social_task = generate_social_captions(listing_context, branding_context)
    description_task = generate_listing_description(listing_context)
    announcement_task = generate_just_listed(listing_context, branding_context)
    email_task = generate_email_template(listing_context, branding_context)
    
    # Await all tasks
    social_captions = await social_task
    listing_description = await description_task
    just_listed = await announcement_task
    email_subject, email_body = await email_task
    
    return MarketingKit(
        social_captions=social_captions,
        listing_description=listing_description,
        just_listed_post=just_listed,
        email_subject=email_subject,
        email_body=email_body,
        generated_at=datetime.utcnow().isoformat()
    )


def build_listing_context(listing: ListingData) -> str:
    """Build a context string from listing data for prompts"""
    parts = [f"Property: {listing.address}"]
    
    if listing.price:
        parts.append(f"Price: ${listing.price:,}")
    if listing.bedrooms:
        parts.append(f"Bedrooms: {listing.bedrooms}")
    if listing.bathrooms:
        parts.append(f"Bathrooms: {listing.bathrooms}")
    if listing.sqft:
        parts.append(f"Square Feet: {listing.sqft:,}")
    if listing.year_built:
        parts.append(f"Year Built: {listing.year_built}")
    if listing.property_type:
        parts.append(f"Type: {listing.property_type}")
    if listing.features:
        parts.append(f"Features: {', '.join(listing.features[:5])}")
    if listing.description:
        parts.append(f"Description: {listing.description[:500]}")
    
    return "\n".join(parts)


def build_branding_context(branding: AgentBranding) -> str:
    """Build agent branding context for prompts"""
    parts = []
    if branding.agent_name:
        parts.append(f"Agent: {branding.agent_name}")
    if branding.brokerage:
        parts.append(f"Brokerage: {branding.brokerage}")
    if branding.phone:
        parts.append(f"Phone: {branding.phone}")
    if branding.email:
        parts.append(f"Email: {branding.email}")
    if branding.tagline:
        parts.append(f"Tagline: {branding.tagline}")
    
    return "\n".join(parts)


async def generate_social_captions(listing_context: str, branding_context: str) -> list:
    """Generate social media captions for different platforms"""
    
    prompt = f"""Generate 3 social media captions for this real estate listing.

{listing_context}

{f"Agent info: {branding_context}" if branding_context else ""}

Create:
1. An Instagram caption (engaging, emoji-friendly, with relevant hashtags)
2. A Facebook caption (slightly longer, community-focused)
3. A LinkedIn caption (professional, investment-focused)

For each, include:
- The caption text
- 5-7 relevant hashtags
- A clear call to action

Format as JSON array with objects containing: platform, caption, hashtags (array), call_to_action"""

    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a real estate marketing expert. Generate engaging, authentic social media content. Avoid clichés like 'dream home' or 'won't last long'. Be specific about the property's features."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        response_format={"type": "json_object"}
    )
    
    try:
        import json
        result = json.loads(response.choices[0].message.content)
        captions = result.get('captions', result.get('social_captions', []))
        
        return [
            SocialCaption(
                platform=c.get('platform', 'instagram'),
                caption=c.get('caption', ''),
                hashtags=c.get('hashtags', []),
                call_to_action=c.get('call_to_action')
            )
            for c in captions
        ]
    except:
        return []


async def generate_listing_description(listing_context: str) -> str:
    """Generate an MLS-ready listing description"""
    
    prompt = f"""Write a compelling MLS listing description for this property.

{listing_context}

Guidelines:
- 150-250 words
- Lead with the most compelling feature
- Be specific, not generic
- Avoid overused phrases like "move-in ready" or "won't last long"
- Mention the neighborhood/location appeal
- End with a call to action

Write the description only, no preamble."""

    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a real estate copywriter. Write compelling, accurate listing descriptions."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )
    
    return response.choices[0].message.content.strip()


async def generate_just_listed(listing_context: str, branding_context: str) -> str:
    """Generate a 'Just Listed' announcement post"""
    
    prompt = f"""Write a "Just Listed" announcement for social media.

{listing_context}

{f"Agent info: {branding_context}" if branding_context else ""}

Guidelines:
- Start with "🏠 JUST LISTED" or similar
- Keep it punchy and scannable
- Highlight 3-4 key features
- Include price prominently
- End with clear call to action
- Use some emojis but don't overdo it

Write the post only."""

    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a real estate social media expert."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )
    
    return response.choices[0].message.content.strip()


async def generate_email_template(listing_context: str, branding_context: str) -> tuple:
    """Generate an email template for sphere outreach"""
    
    prompt = f"""Write an email to send to my sphere (past clients, friends, family) about this new listing.

{listing_context}

{f"Agent info: {branding_context}" if branding_context else ""}

Guidelines:
- Subject line should be attention-grabbing but not spammy
- Tone: friendly, personal, not salesy
- Mention "know anyone looking?" angle
- Keep body under 150 words
- Include the listing details naturally

Return as JSON with "subject" and "body" fields."""

    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a real estate agent writing to your personal network."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        response_format={"type": "json_object"}
    )
    
    try:
        import json
        result = json.loads(response.choices[0].message.content)
        return result.get('subject', 'New Listing Alert'), result.get('body', '')
    except:
        return 'New Listing Alert', ''
