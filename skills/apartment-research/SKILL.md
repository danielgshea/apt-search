---
name: apartment-research
description: Use this skill to conduct structured apartment research in NYC using web search. This skill provides the search strategy, comparison framework, and reporting format for finding apartments. Use AFTER gathering requirements via the apartment-search-intake skill.
license: MIT
compatibility: designed for deepagents-sdk
allowed-tools: internet_search
---

# apartment-research

## Overview

This skill guides you through conducting thorough apartment research using the `internet_search` tool. It covers search strategy, source prioritization, comparison methodology, and how to present findings.

## Instructions

### 1. Plan your search strategy

Based on the user's confirmed criteria from the intake, create a todo list with the following search phases:

- **Phase 1: Major listing platforms** — Search for current listings matching criteria
- **Phase 2: Neighborhood-specific searches** — Deep dive into preferred neighborhoods
- **Phase 3: Price validation** — Verify pricing expectations are realistic
- **Phase 4: Commute verification** — Confirm commute times from candidate areas
- **Phase 5: Compile and compare** — Organize findings into a report

### 2. Execute searches

#### Phase 1: Major listing platforms

Run targeted searches on major NYC rental platforms. Use queries like:
- `"[neighborhood] [bedrooms] apartment rent $[budget range] site:streeteasy.com"`
- `"[neighborhood] apartments for rent [bedrooms] [budget]"`
- `"NYC [neighborhood] rental listings [month] [year]"`

Prioritize results from these trusted sources:
1. **StreetEasy** — NYC's most comprehensive rental platform
2. **Apartments.com** — Large inventory with good filters
3. **Zillow** — Broad coverage
4. **Naked Apartments** — NYC-focused
5. **Compass** — Quality listings
6. **Craigslist NYC** — Sometimes has deals, but verify carefully

#### Phase 2: Neighborhood-specific searches

For each preferred neighborhood, search for:
- Current average rents for the desired apartment size
- Recent rental market trends (are prices rising or falling?)
- Neighborhood safety and livability information
- Proximity to subway lines relevant to the user's commute

Use queries like:
- `"average rent [bedrooms] [neighborhood] NYC [current year]"`
- `"[neighborhood] NYC rental market trends"`
- `"best streets to live [neighborhood] NYC"`

#### Phase 3: Price validation

Verify the user's budget is realistic for their desired area:
- `"median rent [neighborhood] [bedrooms] NYC [current year]"`
- `"most affordable neighborhoods NYC near [commute destination]"`
- If budget is tight, proactively search for nearby alternatives:
  - `"neighborhoods similar to [preferred area] cheaper rent NYC"`

#### Phase 4: Commute verification

For the top candidate neighborhoods/listings:
- `"commute time [neighborhood] to [workplace] subway NYC"`
- `"transit options [neighborhood] NYC"`
- Verify that commute times match the user's maximum

### 3. Evaluate and compare listings

For each promising listing or area, evaluate against these criteria:

| Factor | Weight | Details |
|--------|--------|---------|
| Price vs. budget | High | Is it within range? What's the total cost (rent + utilities)? |
| Commute time | High | Does it meet the maximum? Which lines? |
| Neighborhood match | Medium | Does it match the vibe/preferences? |
| Amenities match | Medium | How many must-haves does it check? |
| Deal-breakers | Critical | Any present = disqualify |
| Pet policy | Critical (if applicable) | Verified pet-friendly? |
| Value | Medium | How does price compare to area average? |

### 4. Present findings

Organize your report in this format:

```markdown
# NYC Apartment Search Results

## Market Overview
Brief summary of the current rental market in the target neighborhoods.

## Top Recommendations

### 1. [Listing/Area Name]
- **Address/Area:** [details]
- **Price:** $X,XXX/month
- **Size:** [bedrooms/bathrooms, sq ft if available]
- **Commute:** [X minutes via subway line]
- **Key features:** [bullet list]
- **Link:** [URL if available]
- **Why this is a good fit:** [1-2 sentences]

### 2. [Next listing...]
[repeat format]

## Alternative Neighborhoods to Consider
If the search revealed better-value alternatives, list them with reasoning.

## Budget Reality Check
How the user's budget compares to market rates. Any adjustments to suggest.

## Tips for This Search
- Specific advice based on their criteria
- Best times to look
- Red flags to watch for
- Broker fee expectations

## Next Steps
- Recommended actions (schedule viewings, apply, etc.)
- Documents to prepare
- Timeline recommendations
```

### 5. Iterate based on feedback

After presenting findings, ask the user:
- Are any of these close to what you're looking for?
- Should we adjust any criteria and search again?
- Want to dive deeper into any specific neighborhood or listing?
- Should we look at different price ranges or neighborhoods?

Be prepared to refine and re-search based on their feedback.
