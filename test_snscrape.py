import snscrape.modules.twitter as sntwitter
import itertools

hashtag = "python"
print(f"Scraping #{hashtag}...")

try:
    scraper = sntwitter.TwitterSearchScraper(f"#{hashtag}")
    for idx, tweet in enumerate(itertools.islice(scraper.get_items(), 5)):
        text = getattr(tweet, "rawContent", getattr(tweet, "content", "No content"))
        print(f"Tweet {idx+1}: {text}")
except Exception as e:
    print("Error:", type(e), e)
