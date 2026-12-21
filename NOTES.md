Fashion Tech Breakthrough!

Learning the vocabulary
## 1. Sell-through rate
**Definition:** The percentage of available items that sold during a period
Sell-through rate is important to be able to tell what items are selling and which ones aren’t. Which items are being overstocked and which ones are being understocked based off of sales.

## 2. Days to sell
**Definition:** The average number of days between listing an item and selling it
If your brands idea is to keep up with trends and seasons, then you would want to sell items preferably $60 in 5 days. You don’t want items to sit for 60 days for $80 each and then the trend and season changes.

## 3. Comps (comparable sales)
Comparable sales is important to make your item competitive in the market since you'll be going based off of sold prices. If similar items keep selling at a specific price, then that's market value. You either want to match, go slightly more expensive if you have time to wait and take offers, or list at a lower than market price if you want to sell it quickly.

## 4. Price realization
**Definition:** Sold price / asking price (ex: listed at $100, sold at $70 = 70%)
If listings for a brand keep dropping in price before they sell, then demand was likely not as high as expected. A brand might change price for an item if it’s going out of trend or going out of season. Or if they’re dropping a new batch of clothing and need to refresh their stock out

## 5. Supply v Demand
Supply = how many are listed
Demand = how many people are buying
Some clothing hold value in the world of archival clothing or style. Brands such as 2000s Cop Copine are a better buy than a bigger brand because they are statement pieces of their time. They shaped a certain style of a certain time, which people crave. Their pieces over time hold more value, because of quality and style and demand. The rarity of finding them is also important. You can’t go to any store and find cop copine, there are vintage resellers who specifically focus their work and archiving around even just a singular brand such as cop copine, or yohji Yamamoto.

## 6. Vintage v retro v y2k
Vintage pieces are pieces that are 20+ years old, such as 2002 and show the influences and styles of that time. Retro are current pieces in the current market that try to replicate the vintage feel through created pieces inspired by them. Y2K are clothing pieces inspired by the 2000s era, whether that is hip hop, rap, indie sleaze, emo rock, etc. But it is also a term used for original early-2000s pieces

## 7. Dating a garment
You can use things such as the zip, the logo (because brands like Levis change their logos over the years), the type of hardware used such as buttons, the stitching, the material, the care tag can have production codes, time specific styles such as shoulder pads, pleats, etc

## Check question
40 Jaded London listings sold this month, and there are 200 active listings. What's the sell-through rate? Is a low sell-through always bad?
**Reseller version:** 40 / 200 = 20%
**Retail version:** 40 / (40 + 200) = 17%

**Is low sell-through always bad?** No, it depends on the cause.
- **Not bad:** niche or premium brands like Jaded London. Their pieces cost more and are made for a specific audience, so they sell slower but are worth it to the right buyer.
- **Bad:** when it's caused by too much supply, overpricing, or trend items losing value while they sit. That inventory is depreciating.
- **How to tell:** check price realization. High realization means a healthy niche market. Falling prices mean oversupply or overpricing.

## Project overview
Trying to solve the problem of knowing which brands and eras actually hold their value, which ones sell fast, and which ones are oversupplied
Track vintage and niche brand listings over time and turn them into numbers
I'm trying to answer questions such as the following: Do 90s pieces hold better value than Y2K?
To get even more specific...
*Sell-through rate*: is the brand moving?
*Days to sell*: how fast?
*Price realization*: are sellers getting their asking price, or cutting it?
*Comps*: what do similar items actually sell for?
*Supply v demand*: how crowded is the market?

## Met API Fields
*Useful fields for the project:*

- **objectName**: The type of object (ex: "Dress"). Tells us what kind of clothing it is, even though values are often generic.
- **title**: The name given to the piece. Also often generic ("Dress"), so it's more useful combined with other fields.
- **artistPrefix**: A qualifier on the designer, like "Designed by," "Attributed to," or "House of." "Attributed to" means the museum isn't certain, which connects to authenticity, a big factor in resale price.
- **artistDisplayName**: The designer or brand. Important because brands have different lines at different price points (ex: Comme des Garcons main line vs. Tricot vs. CDG Play).
- **objectDate**: Free text describing when the piece was made ("ca. 1925," "spring/summer 1997"). Messy, but it contains season info (SS/FW) worth extracting later, since runway seasons can affect value.
- **objectBeginDate / objectEndDate**: The museum's estimated date range as clean numbers (ex: "ca. 1925" -> 1920–1930). The most reliable fields for sorting by year and grouping by decade, which makes them key for the era layer.
- **medium**: Materials used. Material affects price (real leather vs. faux, silk vs. polyester).
- **culture**: Where the piece comes from (ex: "American," "French," "Japanese"). Usually filled in for clothing, unlike city/country. Origin can affect desirability (Japanese designers, Custo Barcelona).
- **primaryImageSmall**: Link to the garment's image. Needed for the visual side of the tool.
- **objectURL**: Link to the object's page on The Met's website, so users can click through.

*Fields I considered but are less useful:*
- **measurements**: The museum's physical measurements, often empty for garments. Size matters in resale, but that data will come from eBay listings instead.
- **geographyType / city / country**: Often blank for clothing, so `culture` is more reliable.

*Big picture:* The Met gives us history (era, designer, material), not prices. Prices and sell-through will come from eBay. The project connects the two:
- designer <> brand
- medium <> material
- date <> "vintage 90s" in a listing title

*A hypothesis to test later:* Do certain sizes hold more value in vintage? (Vintage often runs small, so larger sizes may be rarer? Or are smaller sizes still more sought after in general?)

## Concept Check
1. Why does the search endpoint return only IDs instead of full garment details?
The size of the data it gives back would be way too large. We only need specific pieces and details, not the full full scope
"This is the 'search, then fetch' pattern: get a lightweight list of IDs first, then request full details only for the items you need. It keeps responses fast and avoids wasting bandwidth."
2. What does a 429 status code mean, and what might cause it?
Too many requests. Sending too many calls per second or min
"APIs use rate limits to protect their servers. To avoid a 429, add a pause between requests with time.sleep() when looping."

## Notes for my decade column
Decade column: the decade of the arliest year the museum thinks that piece of garment could be from
Imporant: decade from begin_date can be misleading for "ca." and range dates (ex: "ca. 1882" -> begin 1877 -> 1870s)
    Prob fix: fetch objectEndDate and use the midpoint

## Questions about decade & decade_from_begin columns
1. What do most of these date values have in common?
Most of these date are whole years, ex: 1890, 1840, 1760, etc
They also mostly all (with the expection of the range one) have ca., meaning circa
2. Is there one that's different from the rest?
Yes, id 159216 has a year range: 1840-60
The rest are all just singular years
3. Did the midpoint fix put them in a better decade?
Yes. For all 7 "ca." garments, the new decade matches the year the museum wrote. The old method pushed every one of them into the decade before, because begin_date is the earliest possible year.
4. row 11, "1840–60." The museum is saying it could be from anywhere in a 20-year span. Your fix puts it in the 1850s. Is that "right"? Is there even a right answer? What might a reseller or curator do with an item like this?
I think it can vary from piece to piece, if a garment has techniques or styles emphasizing was was popular from other pieces during that decade, then the estimated decade could be correct. It just depends on visual representation.

## NOTE AFTER SAVING DATA
TO FIX: Right before my save data, I filtered garments with no designer listed, but after aaving to CSV and reloading, it turns empty strings ('') into NaN. My original filter by '' will no longer work so I need to handle missing values consistently

## Met data findings
Q1, decades:
Which decades show up most?
1880s
Which decades are missing?
1770-1800s, 1860, 1900, 1910, 1970
Can you trust these results with only 50 garments, which were just the first 50 the search returned? Why or why not?
I can't trust these results with only 50 garments. It's too small of a sample size. It's the first 50 results in whatever order the API returns. A larger or random sample would be needed to draw conclusions about the whole collection. Decades that might be missing could appear with a bigger sample size.
Q2, fabrics:
What fibers and decorations define the 1920s vs. the 1990s?
1920s used a lot of silk, metal, and wool
1990s used polysester, cotton, synthetics, etc
What explains the shift?
The decades surrounding the 1920s focused on craftsmiths who focused on using natural materials/what they had from the environment around them to create clothing. In the 1990s production, factories, and demand changed the materials used to continue pushing large amount of garments into the market. Polyester and synthetic materials were also used for more innovated designs since the materials were new and exciting.
Q3, designers:
How many garments have no designer? (22 of 50)
22
Which designers show up most?
Claire McCardell - 3
Azzedine Alaia - 2
House of Chanel - 2

Surprise finding:
Look at garments with no designer: what era and culture are they?
Most of them were from the 1880s
And most of them were American
Look at which garments have images: what pattern do you see, and why might it happen?
Only 2 of 28 designer garments have images, compared with 20 of 22 no-designer garments. Images stop around 1900: every garment with an image is from before then. The likely reason is copyright: modern designers' works are still protected, while older pieces are free to share. The one exception is 81512, an 1880s dress with no image. It's also the least documented piece (no designer, 'probably American,' 'ca. 1882'), so it likely just hasn't been photographed or digitized yet.

## eBay API
1. Unable to get sold prices directly from eBay, what's the workaround?
Take regular snapshots of active listing and treat a dispearrance as a probable sale. I say probable because there can be several different reasons why a item gets deleted. 
- The listing can expire
    - from an aunction listing with no bids
    - or a fixed price listing runs out
- The seller relists it
    -  The item then comes back looking like a new item with a new ID
- Item gets sold elsewhere
    - Resellers usually crosslist items on other apps such as Vinted or Depop or Mercari, so if it sells on any other site, the ebay listing will get taken down. 

Production keyset required a Marketplace Account Deletion exemption. Commitment: store only listing details (title, price, condition, dates, item ID), never eBay user data (usernames, user IDs, names, emails, addresses).

## eBay listing fields

### 1. Plain vs. nested
- **Plain values:** title, condition, conditionId, bidCount, itemCreationDate, itemEndDate
- **Dictionaries:** price, currentBidPrice, image, seller, itemLocation
- **Lists:** buyingOptions, categories (a list of dictionaries), thumbnailImages, additionalImages

### 2. Price
- Get the number with two steps: `first_listing["price"]["value"]`
- Problem: the value is a **string** ('252.00'), not a number, so it can't be averaged or compared.
- Fix: convert with `float(...)` -> 252.0
- Currency is a separate field (`price["currency"]`), so always check it before comparing prices.

### 3. Fields mapped to Step 1 vocabulary
- `price` -> asking price for **comps** and the denominator in **price realization**
- `currentBidPrice` -> the market's live bid on auctions, an estimate of what buyers will pay
- `bidCount` -> a **demand** signal (more bids = more buyer interest)
- `itemCreationDate` -> the start of **days to sell**
- `itemEndDate` -> NOT the sale date. It's the **scheduled** end of the listing's run (here exactly 7 days after creation). A listing can disappear before it if it sells early.
- `total` (top level of the search response) -> **supply**: how many active listings exist for the brand
- `condition` -> affects price, so comps should compare items in similar condition

### 4. Do not store
- `seller` (username, feedback): eBay user data. Storing it would break the Marketplace Account Deletion exemption commitment.
- `itemLocation`: partial ZIP tied to the seller. Leave it out to be safe.

### 5. Which price for comps?
Ideally the final sold price, but eBay doesn't provide it. So the project uses an **estimated sold price** from the last snapshot before a listing disappears:
- **Auctions:** the last `currentBidPrice` seen, if bidCount > 0. With no bids, it likely didn't sell.
- **Buy It Now:** the last `price` seen. But if "BEST_OFFER" appears in buyingOptions, the real sale price may have been lower, so mark those as less certain.
- Limitation: these are estimates, not true sold prices. Listings can also disappear without selling (ended, relisted, sold on another site).

## parse_listing notes
- `is_auction` is True when buyingOptions includes "AUCTION". A listing can be both an auction AND Buy It Now
- `scheduled_end` is only filled in for listings with a fixed duration. Good 'Til Cancelled (Buy It Now) listings usually have no end date, so it's None
- `scheduled_end` is NOT the sale date. Listings can disappear before if they sell early

## eBay snapshot: brand comparison (2026-12-20)

### Active listings per brand (supply)
- Most: Jean Paul Gaultier
- Fewest: Custo Barcelona (3,192 listings)
- Other totals: Cop Copine 4,479 | CDG Tricot 5,480 | Yohji Yamamoto 25,184
- Caveat: totals count eBay's loose search matches, so they may include some wrong-brand listings.

### What listing titles contain
- Titles often include size, era, style, design, garment type and material.
- CDG Tricot titles often include an AD year code (ex. AD1994), a season code
  (ex. 09AW, 2013SS) or a product code (ex. TN-B006). Useful for the era layer later.

### Brand match check (330 of 400 matched, 70 didn't)
- **CDG Tricot (50 misses):** all false negatives. I searched "CDG Tricot," but sellers write the full name, "Tricot Comme des Garçons."
- **Levi's Engineered (14 -> 3 misses):** most titles used a curly apostrophe (’), which normalize didn't remove. Fixing it resolved 11. 
Remaining:
  - 2 false negatives: word order ("Engineered Levi's") or a word in between ("Levi's 2000s Engineered")
  - 1 true non-match: a Levi's 514 "Engineered for Movement" (not the Engineered line)
- **Cop Copine (2 misses):**
  - "Copain Copine": true non-match (a different brand)
  - "Cop.Copine": false negative. normalize turns it into "copcopine" (no space).
    Need to handle punctuation with no space after it.
- **Marithe Francois Girbaud (2 misses):** both false negatives. The words were in a different order ("Marithe Girbaud Francois").
- **Custo Barcelona (2 misses):**
  - "Custom Vintage": true non-match. A substring trap: "custo" appears inside "custom."
  - "Custo Chic": uncertain. Likely not a Custo Barcelona piece

### Takeaway
Most misses were false negatives (the right brand, written differently), caused by:
1. alternate names (Tricot Comme des Garçons)
2. word order (Girbaud, Levi's)
3. punctuation and spacing (curly apostrophe, Cop.Copine)


### Brand match check v2 (after adding exclusions)
**What I changed for v2**
- normalize: remove accents (é -> e, ç -> c), turn periods, hyphens, + and parentheses into spaces, remove both kinds of apostrophe
- BRAND_ALIASES: each brand can be written several ways (ex. "tricot comme des garcons")
- Whole-word matching: all of an alias's words must be in the title, in any order. Fixes word order and avoids substring traps (ex. "custo" inside "custom")
- BRAND_EXCLUDE: phrases that rule a listing out even if an alias matches
  - Custo Barcelona: "hayes". Hayes is marketed as a Custo "sister brand" with no official connection (keyword stuffing). Hayes sells for much less than genuine Custo, so including it would pull Custo's prices down.
  - Levi's Engineered: "engineered for movement". A regular Levi's 514 fit description, not the Engineered line.
- Left "custo" out of the Custo Barcelona aliases: preferring fewer, cleaner matches over catching every listing.

**v2 result: 394 of 400 matched, 6 didn't (all intentional)**
- Copain Copine: different brand
- Custo Chic: uncertain, left out by choice
- Hayes (Custo Barcelona): keyword stuffing, excluded
- Custom Vintage: substring trap
- Comme des Garçons main line: not the Tricot line
- Levi's 514 "Engineered for Movement": not the Engineered line, excluded

**Lessons**
- Most misses were false negatives (the right brand, written differently), caused by alternate names, word order, and punctuation/spacing/accents.
- Loosening a rule catches more real listings but can let in wrong ones. Measure both.
- Some questions can't be answered from the data alone (ex. Hayes vs Custo). Outside research was needed.

**Future**
- Add Comme des Garçons main line as its own brand. Watch the overlap: "comme des garcons" also appears in every Tricot title, so the main line needs a rule like "contains comme des garcons but NOT tricot."

## Brand price comparison
All prices are asking prices on active listings (not sold prices), in USD.
Based on trusted listings only (392 that passed the brand match check).

### Category fix
- First JPG median was $65 -> the search was returning mostly fragrance
  (ex. Le Male, Le Beau). Brand matching couldn't catch it, since the listings
  really were JPG.
- Fix: limited searches to eBay category 11450 (Clothing, Shoes & Accessories).
  JPG median went from $65 -> $295.
- Lesson: filtering at the source is cleaner than cleaning up afterward.
- Category 11450 still includes bags, shoes and sunglasses.
- JPG has sub-lines (Junior Gaultier, JPG Jeans, Soleil, Maille, FUZZI) that may
  price differently, similar to CDG main line vs Tricot.

### Median asking price per brand
Yohji Yamamoto $349.95 -> JPG $295 -> CDG Tricot $172.50 -> Levi's Engineered $112
-> Cop Copine $90 -> Girbaud $89.99 -> Custo Barcelona $88.50 -> Desigual $39

### What the summary table shows
- Used median instead of mean for "typical price," since resale prices have outliers.
- Custo Barcelona had 46 listings instead of 50: 4 didn't match an alias or hit an
  exclusion (ex. Hayes).
- Yohji has the biggest mean - median gap ($827) and a $4,800 max. One $4,800
  listing alone would only raise the mean by about $90, so Yohji has a whole
  high-end tier of expensive pieces, not just one outlier.
- Levi's Engineered ($2.40 gap, $50-$195 range) and CDG Tricot ($8.45 gap,
  $90-$388 range) are priced very consistently.
- Desigual's $9 minimum fits the brand: likely a basic piece or accessory.

### Big-picture finding
Brands split into two pricing styles:
- Consistent: Levi's Engineered, CDG Tricot (mean ≈ median, tight ranges)
- Tiered: Yohji Yamamoto, JPG (a high-end tier pulls the mean far above the median)

### Caveats
- Asking prices, not sale prices. A $4,800 listing doesn't mean anyone will pay it.
- Only 50 listings per brand per snapshot, from one day.

### Buying formats (auction and Best Offer share)
- eBay's Browse API only returns Buy It Now listings by default, and drops auctions
  once they get a bid. First run showed 0% auctions for every brand because of this.
  Fix: added filter buyingOptions:{FIXED_PRICE|AUCTION} to search_listings.
- Lesson: check whether a pattern comes from how the data was collected.

**Auctions are rare (6% at most).** JPG 6.1%, Custo 4.3%, Girbaud 4.0%, Yohji 2.0%,
others 0%. These are only 1-3 listings per brand, so too few to draw conclusions.
Possible reasons for auctions: strong demand could push bids above typical prices,
or sellers of rare pieces may use auctions to let the market set the price
(price discovery). eBay's Best Match sort may also favor Buy It Now in the top 50.

**Best Offer is common for most brands (67-88%), except CDG Tricot (34%).**
Likely reasons: Tricot is niche, sold by specialized resellers to buyers looking
for Tricot specifically, so sellers don't need to negotiate. Tricot also has very
consistent pricing, so sellers are confident in their set prices.
Hypothesis to test: many Tricot listings may come from large professional resellers
(uniform title format, product codes, long number codes).
