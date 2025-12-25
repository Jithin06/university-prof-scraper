import asyncio
from crawl4ai import AsyncWebCrawler

async def get_department_data(url):
    async with AsyncWebCrawler(verbose=True) as crawler:
        result = await crawler.arun(url=url)
        # This returns clean markdown by default, perfect for LLMs
        return result.markdown

if __name__ == "__main__":
    # Example usage
    url = "https://cs.stanford.edu/directory/faculty"
    markdown_content = asyncio.run(get_department_data(url))
    print(markdown_content[:500]) # Print first 500 chars