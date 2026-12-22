"""Take a daily snapshot of eBay listings for tracked brands and save it to data/."""

# Built-in modules
import os
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

# Installed packages
import pandas as pd
import requests
from dotenv import load_dotenv

# Paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"

# eBay API
EBAY_TOKEN_URL = "https://api.ebay.com/identity/v1/oauth2/token"
EBAY_SCOPE = "https://api.ebay.com/oauth/api_scope"
EBAY_SEARCH_URL = "https://api.ebay.com/buy/browse/v1/item_summary/search"
CLOTHING_CATEGORY_ID = "11450"  # eBay category: Clothing, Shoes & Accessories (keeps out fragrance, etc.)

# Some brands to track
BRANDS = [
    "Cop Copine",
    "Custo Barcelona",
    "CDG Tricot",
    "Comme des Garcons",
    "Junya Watanabe",
    "Yohji Yamamoto",
    "Marithe Francois Girbaud",
    "Desigual",
    "Jean Paul Gaultier",
    "Levi's Engineered",
    "Jaded London",
    "Miss Sixty",
]

# Ways sellers write each brand, already normalized (lowercase, no accents or apostrophes).
BRAND_ALIASES = {
    "Cop Copine": ["cop copine"],
    "Custo Barcelona": ["custo barcelona"],
    "CDG Tricot": ["tricot comme des garcons", "cdg tricot"],
    "Comme des Garcons": ["comme des garcons", "cdg"],
    "Junya Watanabe": ["junya watanabe", "junya"],
    "Yohji Yamamoto": ["yohji yamamoto", "yohji"],
    "Marithe Francois Girbaud": ["marithe francois girbaud", "girbaud"],
    "Desigual": ["desigual"],
    "Jean Paul Gaultier": ["jean paul gaultier", "gaultier"],
    "Levi's Engineered": ["levis engineered"],
    "Jaded London": ["jaded london"],
    "Miss Sixty": ["miss sixty"],
}

# Phrases that rule a listing OUT even if an alias matches.
BRAND_EXCLUDE = {
    "Custo Barcelona": ["hayes"],                       # Hayes pieces keyword-stuffed with "Custo Barcelona"
    "Levi's Engineered": ["engineered for movement"],   # regular Levi's fit description, not the Engineered line
    # Keep the CDG main line separate from its sub-lines, which price differently
    "Comme des Garcons": ["tricot", "junya", "play"],
}

# Functions
def get_token(client_id, client_secret):
    """Exchange eBay app credentials for an access token. Return the token, or None if it failed."""
    response = requests.post(
        EBAY_TOKEN_URL,
        auth=(client_id, client_secret),
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data={"grant_type": "client_credentials", "scope": EBAY_SCOPE},
    )
    if response.status_code != 200:
        print("Token request failed:", response.status_code, response.text)
        return None
    return response.json()["access_token"]


def search_listings(token, query, limit=50, category_id=CLOTHING_CATEGORY_ID):
    """Search active eBay US listings in one category (clothing by default).
    Return the response data, or None if it failed."""
    response = requests.get(
        EBAY_SEARCH_URL,
        headers={
            "Authorization": f"Bearer {token}",
            "X-EBAY-C-MARKETPLACE-ID": "EBAY_US",
        },
        params={
            "q": query,
            "limit": limit,
            "category_ids": category_id,
            # eBay returns only Buy It Now by default; this includes auctions too
            "filter": "buyingOptions:{FIXED_PRICE|AUCTION}",
        },
    )
    if response.status_code != 200:
        print("Search failed:", response.status_code, response.text)
        return None
    return response.json()


def to_float(value):
    """Convert text to a decimal number. Return None if the value is missing."""
    if value is None:
        return None
    return float(value)


def parse_listing(listing):
    """Pick the fields we need from one eBay listing. Never includes seller data
    (required by the eBay Marketplace Account Deletion exemption)."""
    return {
        "item_id": listing.get("itemId"),
        "title": listing.get("title"),
        "price": to_float(listing.get("price", {}).get("value")),
        "currency": listing.get("price", {}).get("currency"),
        "condition": listing.get("condition"),
        "is_auction": "AUCTION" in listing.get("buyingOptions", []),
        "has_best_offer": "BEST_OFFER" in listing.get("buyingOptions", []),
        "bid_count": listing.get("bidCount"),
        "current_bid": to_float(listing.get("currentBidPrice", {}).get("value")),
        "created": listing.get("itemCreationDate"),
        "scheduled_end": listing.get("itemEndDate"),
        "image_url": listing.get("image", {}).get("imageUrl"),
        "item_url": listing.get("itemWebUrl"),
    }


def snapshot_brand(token, brand, limit=50):
    """Search eBay for one brand. Return (DataFrame of listings, total), or (None, None) if it failed."""
    results = search_listings(token, brand, limit=limit)
    # Two Nones because callers unpack two values: df, total = ...
    if results is None:
        return None, None

    listings = results.get("itemSummaries", [])
    rows = [parse_listing(listing) for listing in listings]

    df = pd.DataFrame(rows)
    # eBay doesn't tag listings with our search term, so label every row with the brand searched
    df["brand"] = brand
    # "total" = all active listings matching the search (supply signal)
    return df, results.get("total")


def remove_accents(text):
    """Turn accented letters into plain ones (é -> e, ç -> c)."""
    decomposed = unicodedata.normalize("NFKD", text)
    return decomposed.encode("ascii", "ignore").decode("ascii")


def normalize(text):
    """Normalize text for matching: remove accents, lowercase, turn periods,
    hyphens, + and parentheses into spaces, and remove apostrophes."""
    return (
        remove_accents(text)
        .lower()
        .replace(".", " ")
        .replace("-", " ")
        .replace("+", " ")
        .replace("(", " ")
        .replace(")", " ")
        .replace("'", "")
        .replace("’", "")
    )


def alias_matches(alias, title):
    """Return True if all the alias's words are in the title's words (any order)."""
    title_words = normalize(title).split()
    alias_words = alias.split()
    return all(word in title_words for word in alias_words)


def title_matches_brand_v2(row):
    """Return True if any brand alias is in the title and no exclusion phrase is."""
    aliases = BRAND_ALIASES.get(row["brand"], [])
    exclusions = BRAND_EXCLUDE.get(row["brand"], [])
    has_alias = any(alias_matches(alias, row["title"]) for alias in aliases)
    has_exclusion = any(alias_matches(phrase, row["title"]) for phrase in exclusions)
    return has_alias and not has_exclusion


def main():
    """Fetch every tracked brand, check brand matches, and save today's snapshot."""
    # Load credentials from .env
    load_dotenv()
    client_id = os.getenv("EBAY_CLIENT_ID")
    client_secret = os.getenv("EBAY_CLIENT_SECRET")

    # Get a token; stop if it failed
    token = get_token(client_id, client_secret)
    if token is None:
        print("Could not get a token. Stopping.")
        return

    # Snapshot each brand
    tables = []
    totals = {}
    for brand in BRANDS:
        print("Fetching", brand)
        table, total = snapshot_brand(token, brand)
        if table is None:
            continue

        tables.append(table)
        totals[brand] = total

        time.sleep(0.5)  # pause to stay within eBay's rate limits

    # Stop if no brand could be fetched (pd.concat can't combine an empty list)
    if not tables:
        print("No brands fetched. Stopping.")
        return

    # Combine, timestamp, and check brand matches
    combined = pd.concat(tables, ignore_index=True)
    run_time = datetime.now(timezone.utc).isoformat()
    combined["snapshot_at"] = run_time
    # Each brand's total active listings on eBay that day (supply signal)
    combined["total_listings"] = combined["brand"].map(totals)
    combined["brand_match_v2"] = combined.apply(title_matches_brand_v2, axis=1)

    # Save with today's date
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    file_path = DATA_DIR / f"ebay_snapshot_{today}.csv"
    combined.to_csv(file_path, index=False)

    # Summary
    print("Rows saved:", len(combined))
    print("Trusted rows:", combined["brand_match_v2"].sum())
    print("Saved to:", file_path)


if __name__ == "__main__":
    main()
