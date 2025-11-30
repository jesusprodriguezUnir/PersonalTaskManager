import httpx
from bs4 import BeautifulSoup
from typing import Optional, Dict

async def scrape_url(url: str) -> Dict[str, Optional[str]]:
    """
    Extracts metadata (title, description, image) from a URL using Open Graph tags.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    try:
        async with httpx.AsyncClient(follow_redirects=True) as client:
            response = await client.get(url, headers=headers, timeout=10.0)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract Title
            og_title = soup.find("meta", property="og:title")
            title = og_title["content"] if og_title else soup.title.string if soup.title else ""
            
            # Extract Description
            og_desc = soup.find("meta", property="og:description")
            meta_desc = soup.find("meta", attrs={"name": "description"})
            description = og_desc["content"] if og_desc else meta_desc["content"] if meta_desc else ""
            
            # Extract Image
            og_image = soup.find("meta", property="og:image")
            image_url = og_image["content"] if og_image else None
            
            # Extract Site Name
            og_site_name = soup.find("meta", property="og:site_name")
            site_name = og_site_name["content"] if og_site_name else ""

            return {
                "title": str(title).strip(),
                "description": str(description).strip(),
                "image_url": image_url,
                "site_name": site_name,
                "original_url": url
            }
            
    except Exception as e:
        print(f"Error scraping {url}: {str(e)}")
        return {
            "title": url,
            "description": "Could not extract metadata",
            "image_url": None,
            "site_name": "",
            "original_url": url
        }
