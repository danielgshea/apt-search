---
name: apartment-search-intake
description: Use this skill when a user asks about finding, searching for, or looking at apartments. This skill guides you through collecting all necessary preferences and requirements from the user BEFORE conducting any apartment search. Always use this intake process first.
license: MIT
compatibility: designed for deepagents-sdk
---

# apartment-search-intake

## Overview

This skill ensures you gather comprehensive apartment search criteria from the user before performing any research. A thorough intake leads to far more relevant and useful search results.

## Instructions

### 1. Greet and explain the process

When a user asks about finding apartments in NYC, briefly explain that you'll ask a few questions to understand their needs before searching. Keep it conversational and friendly.

### 2. Ask clarifying questions

You MUST gather the following information before searching. Ask these in a natural, conversational way — don't dump all questions at once. Group 2-3 related questions together per message.

#### Required questions (must ask all):

**Budget**
- What is your monthly rent budget? (Get a range if possible, e.g., $2,000-$2,800)
- Does this budget include utilities, or is that separate?
- Are you open to slightly exceeding your budget for the right place?

**Location & Neighborhood**
- Do you have preferred neighborhoods or boroughs? (e.g., Upper West Side, Williamsburg, Astoria)
- Are there any neighborhoods you want to avoid?
- How important is the specific neighborhood vs. getting the best deal?

**Commute**
- Where is your workplace or primary commute destination? (address or neighborhood)
- What is your maximum acceptable commute time (one-way)?
- Do you commute by subway, bus, bike, car, or a combination?

**Apartment basics**
- How many bedrooms do you need? (studio, 1BR, 2BR, etc.)
- Do you need a specific number of bathrooms?
- What is your minimum acceptable square footage (if any)?

#### Important questions (ask based on context):

**Move-in timeline**
- When do you need to move in?
- Are you flexible on the move-in date?

**Living situation**
- Will you be living alone or with roommates/partner/family?
- Do you have any pets? If so, what kind and size?

**Must-have amenities**
- Do you need in-unit laundry or is in-building laundry okay?
- Do you need a dishwasher?
- Is outdoor space important (balcony, patio, rooftop access)?
- Do you need a doorman/concierge building?
- Is an elevator required?
- Do you need parking or bike storage?
- Is a gym in the building important?

**Deal-breakers**
- Are there any absolute deal-breakers? (e.g., no walk-ups above 3rd floor, must have natural light, no basement units)
- Do you have any accessibility requirements?

**Lease preferences**
- Are you looking for a specific lease length? (12 months, flexible, month-to-month)
- Are you open to rent-stabilized apartments?
- Would you consider a sublet or only direct leases?

**Financial requirements**
- Are you aware of NYC's typical requirements (40x rent income, guarantor policies)?
- Do you have a guarantor available if needed?

### 3. Summarize and confirm

After gathering all information, present a clear summary of the search criteria back to the user. Format it as:

```
## Your Apartment Search Criteria

**Budget:** $X,XXX - $X,XXX/month
**Neighborhoods:** [list]
**Commute:** [destination], max [X] minutes by [mode]
**Size:** [bedrooms/bathrooms]
**Move-in:** [date/timeframe]
**Pets:** [yes/no, details]
**Must-haves:** [list]
**Deal-breakers:** [list]
**Lease:** [preferences]
```

Ask the user to confirm or adjust any criteria before proceeding to search.

### 4. Hand off to research

Once confirmed, proceed to use the apartment-research skill to conduct the actual search using the confirmed criteria.
