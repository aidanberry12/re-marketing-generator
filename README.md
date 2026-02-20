# Real Estate Marketing Content Generator

**Status:** MVP Planning
**Decision Date:** 2026-01-25
**Owner:** Aidan Berry + Greg ⚡

---

## The Pitch (One Line)

> Paste a Zillow link. Get a complete marketing kit in 60 seconds.

---

## Why This Over Lead Qualification?

| Factor | Lead Qual Bot | Marketing Generator ✓ |
|--------|---------------|----------------------|
| Time to MVP | Weeks | Days |
| Technical complexity | High (voice AI) | Medium (API orchestration) |
| Ease of demo | Hard | Easy - show output instantly |
| Cold outreach hook | Trust-dependent | Proof is immediate |
| Dog-fooding | Can't use to market self | CAN use to market self |
| Differentiation | Hard vs Ylopo/CINC | "One-click from URL" is underserved |

---

## Competitive Landscape

### Direct Competitors

| Tool | Focus | Pricing | Key Features | Gap |
|------|-------|---------|--------------|-----|
| **ListingAI** | Listing descriptions | Free tier + paid | Multi-model AI, compliance, websites | Manual input required |
| **RealEstateContent.ai** | Social media content | $99/mo | Social scheduling, FB/IG/LinkedIn/TikTok | Has URL input, but broad focus |
| **Trolto** | Video only | ~$59/mo | Cinematic videos from photos | Video-only, no text content |
| **Write.Homes** | Text content | Unknown | Descriptions, neighborhood guides | No social/video |
| **Xara Cloud** | Visual templates | Unknown | 1-click from MLS ID | Enterprise-focused |

### Our Differentiation

1. **True one-click** — Zillow/Redfin URL → scrape everything automatically
2. **Complete kit** — Not just descriptions OR social OR video. ALL of it.
3. **60-second delivery** — Speed is the headline
4. **Solo agent pricing** — Undercut the $99/mo players

---

## MVP Spec (V1)

### Input
- Zillow or Redfin listing URL
- Agent branding (name, phone, email, logo) — stored in profile

### Processing
1. Scrape listing URL:
   - Address, price, beds/baths/sqft
   - Property photos (up to 10)
   - Listing description (if available)
   - Key features/amenities
2. Generate content via AI
3. Package and deliver

### Output (The "Content Kit")

**Text Content:**
- [ ] 3x Instagram/Facebook captions (different angles)
- [ ] 1x MLS-ready listing description
- [ ] 1x "Just Listed" announcement post
- [ ] 1x Email template for sphere

**Visual Content (V1.1):**
- [ ] Instagram Story template (photo + text overlay)
- [ ] Branded photo with agent info overlay

**Video Content (V2):**
- [ ] Slideshow video with music (15-30 sec)

### Not in MVP
- Scheduling/posting (use their existing tools)
- Multiple listing management
- Team features
- CRM integration

---

## Tech Stack

- **Orchestration:** N8N (Aidan's wheelhouse)
- **Scraping:** Puppeteer/Playwright or scraping API (Apify, ScrapingBee)
- **AI Text:** OpenAI GPT-4 or Claude
- **Image Processing:** Sharp, Canvas API, or Canva API
- **Hosting:** Vercel/Railway for frontend, N8N Cloud or self-hosted
- **Payments:** Stripe

---

## Pricing Strategy

**Target:** $49-79/month (undercut RealEstateContent.ai at $99)

Options:
- Freemium: 3 listings/month free, paid for unlimited
- Flat: $49/month unlimited
- Per-listing: $5/listing (pay-as-you-go)

Recommendation: **Start with per-listing ($5/listing)** to validate willingness to pay before committing to subscription model.

---

## GTM: Cold Outreach Strategy

### Channels (Priority Order)
1. **Cold Email** — Scalable, async, can personalize with their actual listing
2. **LinkedIn DMs** — Higher response rate, more personal
3. **Facebook Groups** — Real estate agent communities
4. **Instagram DMs** — If they have listings posted

### The Hook (Cold Email V1)

Subject: Made this for your [Address] listing (took 60 sec)

---

Hey [First Name],

I built a tool that creates social media content from listing URLs.

Tried it on your [Address] listing — here's what it generated in 60 seconds:
[Screenshot or link to generated content]

If this is useful, I'll give you 10 free listings to try it.

No pitch, no call needed. Just reply "send it" and I'll set you up.

— Aidan

---

### Finding Agents to Contact
- Zillow agent profiles in target markets
- LinkedIn Sales Navigator (filter: Real Estate Agent)
- Instagram hashtags: #justlisted #realestate #realtor
- Facebook groups: "Real Estate Agents of [City]"

---

## Validation Plan

### Before Building MVP
- [ ] 5 discovery calls with agents
- [ ] Confirm pain point is real
- [ ] Confirm willingness to pay
- [ ] Understand current workflow

### Discovery Call Script

**Opening (2 min):**
"Thanks for chatting. I'm building tools for agents and wanted to learn about your marketing workflow. Mind if I ask a few questions?"

**Pain Questions (5 min):**
1. "How do you currently create content for your listings?"
2. "How long does it take you per listing?"
3. "What's the most annoying part of marketing a listing?"
4. "Do you post consistently on social media? Why/why not?"

**Solution Questions (3 min):**
5. "If you could paste a Zillow link and get social posts + listing description in 60 seconds, would that be useful?"
6. "What would that be worth to you per month? Per listing?"

**Close (2 min):**
7. "Would you want early access when it's ready?"
8. "Know any other agents who struggle with this?"

---

## Next Steps

1. [ ] **Aidan:** Do 3-5 discovery calls (Greg will find agents + draft outreach)
2. [ ] **Greg:** Build agent contact list (50 targets)
3. [ ] **Greg:** Draft personalized cold emails for first 10
4. [ ] **Greg:** Prototype N8N workflow (Zillow scrape → AI → output)
5. [ ] **Aidan:** Review and refine based on call feedback

---

## Open Questions

- Which markets to target first? (Austin makes sense given upcoming move)
- Solo agents or teams?
- Pricing model: subscription vs per-listing?
- Should we offer done-for-you as higher tier?
