# Imports feedparser to read RSS feeds.
import feedparser

# Ask user for topic
topic = input("Enter news topic: ")

# Create Google News RSS URL
url = f"https://news.google.com/rss/search?q={topic}&hl=en-IN&gl=IN&ceid=IN:en"

# Read RSS feed, Downloads and parses the RSS feed.
feed = feedparser.parse(url)

print("\n------ Latest News ------")

# Check if news is available
if len(feed.entries) == 0:
    print("No news found.")

else:
    # Display first 10 news articles , enumerate() gives each article a number.
    for i, article in enumerate(feed.entries[:10], start=1):

        print(f"\n{i}. {article.title}")
        print("Link:", article.link)
        print("Published:", article.get("published", "Unknown"))

print("\nNews collection completed!")

# The feedparser library is used to create a simple News Aggregator that collects news from an RSS feed. The program first asks the user to enter a news topic and creates a Google News RSS search URL using that topic. The feedparser.parse() function retrieves and parses the RSS feed into Python data. The program checks whether any articles are available and, if they are, uses a for loop with enumerate() to display the first ten articles. For each article, it displays the headline, link, and publication date. If no articles are found, an appropriate message is displayed. This project demonstrates how RSS feeds can be used to collect and organize information from multiple news sources without requiring a separate news API key.