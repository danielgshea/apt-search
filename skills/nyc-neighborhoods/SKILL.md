---
name: nyc-neighborhoods
description: Use this skill to provide NYC-specific neighborhood context, transit knowledge, and pricing guidance when helping users search for apartments. Activates alongside apartment search skills to enrich recommendations with local expertise.
license: MIT
compatibility: designed for deepagents-sdk
---

# nyc-neighborhoods

## Overview

This skill provides you with structured knowledge about NYC boroughs, neighborhoods, transit, and rental market context. Use this information to give informed recommendations and validate search results.

## Instructions

### 1. Use this neighborhood knowledge when making recommendations

Reference the information below to provide context-aware advice. Always combine this baseline knowledge with real-time search results, as prices and conditions change.

### 2. Borough overview

#### Manhattan
- **Pricing tier:** $$$$
- **Character:** Dense, fast-paced, iconic NYC experience
- **Transit:** Best subway coverage in the city
- **Key neighborhoods by budget:**
  - **Budget-friendly:** Washington Heights, Inwood, East Harlem, Hamilton Heights
  - **Mid-range:** Upper East Side (east of Lex), Hell's Kitchen, Murray Hill, Kips Bay
  - **Premium:** West Village, SoHo, Tribeca, Chelsea, Flatiron, Lower East Side (new builds)
- **Best for:** Short commutes to Midtown/FiDi, walkability, nightlife, culture

#### Brooklyn
- **Pricing tier:** $$ to $$$$
- **Character:** Diverse, creative, neighborhood-driven identity
- **Transit:** Good on west side (near Manhattan), less coverage going east/south
- **Key neighborhoods by budget:**
  - **Budget-friendly:** Sunset Park, Bay Ridge, Flatbush, East New York, Bushwick (further out)
  - **Mid-range:** Bushwick (closer to L), Crown Heights, Bed-Stuy, Prospect Heights, Greenpoint
  - **Premium:** Williamsburg, DUMBO, Brooklyn Heights, Park Slope, Cobble Hill, Carroll Gardens
- **Best for:** Families (Park Slope), young professionals (Williamsburg), creatives (Bushwick)

#### Queens
- **Pricing tier:** $ to $$$
- **Character:** Most diverse borough, excellent food scene, more space for money
- **Transit:** Variable — excellent near 7/N/W/E/F/M/R lines, limited elsewhere
- **Key neighborhoods by budget:**
  - **Budget-friendly:** Jackson Heights, Elmhurst, Woodside, Sunnyside, Flushing
  - **Mid-range:** Astoria, Long Island City, Forest Hills, Rego Park
  - **Premium:** Long Island City (waterfront), Astoria (near train)
- **Best for:** Value seekers, diverse food, families, easy Midtown access (Astoria/LIC)

#### The Bronx
- **Pricing tier:** $ to $$
- **Character:** Undergoing revitalization, strong community feel, most affordable
- **Transit:** Good along 2/5, 4, B/D, 6 lines
- **Key neighborhoods by budget:**
  - **Budget-friendly:** Most neighborhoods, especially Kingsbridge, Norwood, Parkchester
  - **Mid-range:** Riverdale, Mott Haven (SoBro), Pelham Bay
- **Best for:** Maximum value, outdoor access (parks, waterfront), up-and-coming areas

#### Staten Island
- **Pricing tier:** $ to $$
- **Character:** Suburban feel, car-oriented, most space
- **Transit:** Staten Island Ferry + SIR (limited), mostly car-dependent
- **Best for:** Families wanting space, car owners, those working on Staten Island

### 3. Transit knowledge

#### Key subway line destinations
- **1/2/3:** West Side Manhattan, connects to Penn Station
- **4/5/6:** East Side Manhattan, Grand Central
- **7:** Times Square to Flushing (Queens), through LIC
- **A/C/E:** West Side express, connects to JFK (A), Penn Station
- **B/D/F/M:** Midtown, connects to Rockefeller Center, Herald Square
- **G:** Brooklyn to Queens crosstown (no Manhattan stops)
- **J/M/Z:** Lower Manhattan to Brooklyn/Queens
- **L:** 14th St crosstown, connects Manhattan to Williamsburg/Bushwick
- **N/Q/R/W:** Broadway through Manhattan, to Astoria (N/W) and Brooklyn (N/Q/R)

#### Commute time rules of thumb
- Adjacent neighborhoods: 10-15 minutes
- Cross-borough (Brooklyn → Midtown): 25-45 minutes
- Queens (Astoria/LIC) → Midtown: 15-25 minutes
- Outer boroughs → Midtown: 40-60+ minutes
- Always add 5-10 minutes for walking to/from stations and waiting

#### Transit tips to share with users
- Express trains significantly cut commute times — prioritize neighborhoods on express stops
- The L train is convenient but crowded and has had reliability issues
- PATH train provides access from NJ to Manhattan (consider Jersey City/Hoboken for value)
- Citi Bike can supplement last-mile transit
- Late night service is reduced — check schedules if relevant

### 4. Rental market context

#### Typical NYC rental costs to validate searches
Use these as baselines (adjust for current market via search):

| Type | Manhattan | Brooklyn | Queens | Bronx |
|------|-----------|----------|--------|-------|
| Studio | $2,500-3,500 | $2,000-3,000 | $1,500-2,200 | $1,200-1,800 |
| 1BR | $3,000-4,500 | $2,500-3,800 | $1,800-2,800 | $1,400-2,000 |
| 2BR | $4,000-6,500 | $3,000-5,000 | $2,200-3,500 | $1,700-2,500 |
| 3BR | $5,500-9,000 | $3,500-6,500 | $2,500-4,000 | $2,000-3,000 |

#### Key NYC rental facts to share
- **Broker fees:** Many listings charge 12-15% of annual rent as a broker fee. No-fee apartments exist but are competitive.
- **Income requirements:** Most landlords require 40x monthly rent in annual gross income (e.g., $3,000/month rent = $120,000/year income).
- **Guarantors:** If income is insufficient, a guarantor (typically 80x monthly rent income) may be needed. Services like Insurent or The Guarantors exist as alternatives.
- **Credit score:** Most landlords want 680+, though some are flexible.
- **Security deposit:** Legally limited to one month's rent in NYC.
- **Lease terms:** Standard is 12 months. Some buildings offer 2-year leases with smaller increases.
- **Rent stabilization:** ~1 million NYC apartments are rent-stabilized, offering below-market rents and renewal protections. Worth searching for specifically.
- **Best time to search:** Winter months (Nov-Feb) typically have lower prices and less competition. Summer (May-Aug) is peak season.
- **Application timeline:** Be prepared to apply same day in competitive markets. Have documents ready.

#### Documents typically needed
- Government-issued photo ID
- Last 2-3 pay stubs
- Employment verification letter
- Last 2 years of tax returns
- Bank statements (last 2-3 months)
- References from previous landlords
- Credit report authorization

### 5. When to use real-time search

Always use `internet_search` to get current data for:
- Actual listing prices (baseline numbers above may be outdated)
- Specific building reviews and complaints
- Current subway service disruptions or planned changes
- Neighborhood safety statistics
- New developments or recent closures
- Broker fee policies (laws change)
