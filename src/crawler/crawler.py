# This script is used to get all the steamworks documentation that is available online into a markdown format
import os
import asyncio
from pathlib import Path
from urllib.parse import urlparse
from datetime import date
from crawl4ai import AsyncWebCrawler, CrawlerRunConfig

OUTPUT_DIR = Path("../data/steamworks")

# This array will be used to store links to be searched. It starts with the steamworks home
URLS = [
    "https://partner.steamgames.com/doc/home"
]

FORBIDDEN_CHARS = ['/','\\', ':', '*', '?', '"', '<', '>', '|']

# We generate a filename from the URL
def get_filename(url):
    path = urlparse(url).path.strip("/")
    # Don't want the documents to start with doc, we already know that it is a document
    if path.startswith("doc/"):
        path = path[4:]
    return path.replace("/", "_") + ".md"

# Crawler
async def main():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # There are a few things that we do not want to save in our md file in order to make our RAG more effective
    config = CrawlerRunConfig(
        # docToc -> The sidebar, headerContainer -> Big header at the top of the page
        # landingWelcome -> Part of the top header, responsive_footer_ctn -> Footer
        excluded_selector="#docToc, #headerContainer, #landingWelcome, .responsive_footer_ctn"
    )
    
    async with AsyncWebCrawler() as crawler:

        i = 0
        while i < len(URLS):
            # TODO: Recheck
            await asyncio.sleep(1) # Rate limiting as to not overload steam servers
            
            print(f"Crawling: {URLS[i]}")

            result = await crawler.arun(url = URLS[i], config = config)

            if result.success:
                links = result.links
                
                filename = get_filename(URLS[i])
                # We remove forbidden chars
                for char in FORBIDDEN_CHARS:
                    filename = filename.replace(char, "")

                if not filename:
                    filename = "home"

                filepath = OUTPUT_DIR / filename

                # We add meta-data to the top of the crawled webpage markdown representation
                output = f"---\nsource: {URLS[i]}\ntimestamp: {date.today().strftime('%Y-%m-%d')}\ntitle: {filename}\n---\n\n{result.markdown.raw_markdown}"
                
                filepath.write_text(
                    output,
                    encoding="utf-8"
                )

                print(f"Saved: {filepath}")
                for link in links["internal"]:
                    # We exclude redirections, .zip files, other languages a,d websites other than https://partner.steamgames.com
                    if "?goto=" in link["href"].lower() or ".zip" in link["href"].lower() or "?l=" in link["href"].lower() or "https://partner.steamgames.com" not in link["href"].lower():
                        continue
                    if link["href"] not in URLS:
                        URLS.append(link["href"])
                        print(f"Added \"{link["href"]}\" to the list of URLs to vist")
                    else:
                        print(f"Detected \"{link["href"]}\", but was already visited/will be visited.")
            else:
                raise LookupError(f"Crawler Failed: {result.error_message}")
            i += 1
        print()
        print("---------------------------")
        print("Crawler Done! :D")

if __name__ == "__main__":
    asyncio.run(main())