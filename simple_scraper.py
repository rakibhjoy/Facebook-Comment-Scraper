import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def simple_facebook_scraper():
    # Setup session
    session = requests.Session()
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    # Get Facebook post URL from user
    post_url = input("Enter Facebook post URL: ")
    max_comments = int(input("How many comments to scrape? "))
    
    try:
        print("🔄 Fetching page...")
        response = session.get(post_url, headers=headers)
        
        if response.status_code == 200:
            print("✅ Page loaded successfully!")
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Save HTML for debugging
            with open('facebook_page.html', 'w', encoding='utf-8') as f:
                f.write(soup.prettify())
            print("💾 HTML saved to facebook_page.html")
            
            comments = []
            
            # Strategy 1: Look for comment divs
            comment_divs = soup.find_all('div', class_=lambda x: x and 'comment' in x.lower())
            print(f"🔍 Found {len(comment_divs)} potential comment elements")
            
            for i, div in enumerate(comment_divs[:max_comments]):
                text = div.get_text(strip=True)
                if text and len(text) > 5:  # Filter out empty/short texts
                    comments.append({
                        'comment_id': i+1,
                        'text': text,
                        'user': 'Unknown',
                        'timestamp': 'Unknown'
                    })
                    print(f"📝 Comment {i+1}: {text[:50]}...")
                
            return comments
            
        else:
            print(f"❌ Failed to load page. Status: {response.status_code}")
            return []
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return []

# Run the scraper
if __name__ == "__main__":
    print("🚀 Starting Facebook Comment Scraper...")
    comments = simple_facebook_scraper()
    
    if comments:
        # Save to CSV
        df = pd.DataFrame(comments)
        df.to_csv('facebook_comments_simple.csv', index=False)
        print(f"✅ Saved {len(comments)} comments to facebook_comments_simple.csv")
        
        # Preview results
        print("\n📊 Preview of comments:")
        for i, comment in enumerate(comments[:3]):
            print(f"{i+1}. {comment['text'][:100]}...")
    else:
        print("❌ No comments found. Trying Selenium method might work better.")