import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time
import sys

def try_simple_method(url, max_comments):
    """Try simple requests-based method first"""
    print("🔄 Attempting simple method...")
    try:
        session = requests.Session()
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        
        response = session.get(url, headers=headers)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        comments = []
        elements = soup.find_all(['div', 'span'])
        
        for element in elements:
            text = element.get_text(strip=True)
            if text and 20 < len(text) < 500:  # Reasonable comment length
                comments.append({'text': text, 'method': 'simple'})
                
            if len(comments) >= max_comments:
                break
                
        return comments if comments else None
        
    except Exception as e:
        print(f"❌ Simple method failed: {e}")
        return None

def try_selenium_method(url, max_comments):
    """Try Selenium if simple method fails"""
    print("🔄 Attempting Selenium method...")
    try:
        options = webdriver.ChromeOptions()
        options.add_argument('--disable-blink-features=AutomationControlled')
        driver = webdriver.Chrome(options=options)
        
        driver.get(url)
        time.sleep(5)
        
        comments = []
        elements = driver.find_elements(By.XPATH, "//div | //span | //p")
        
        for element in elements:
            text = element.text.strip()
            if text and 20 < len(text) < 500:
                comments.append({'text': text, 'method': 'selenium'})
                
            if len(comments) >= max_comments:
                break
                
        driver.quit()
        return comments if comments else None
        
    except Exception as e:
        print(f"❌ Selenium method failed: {e}")
        return None

def main():
    print("=" * 60)
    print("🚀 FACEBOOK COMMENT SCRAPER - AUTOMATED WORKFLOW")
    print("=" * 60)
    
    # Get inputs
    url = input("📝 Enter Facebook post URL: ").strip()
    max_comments = int(input("🔢 Max comments to scrape (default 20): ") or "20")
    
    print("\n" + "🔄 Starting scraping process..." + "\n")
    
    # Try methods in order
    comments = try_simple_method(url, max_comments)
    
    if not comments:
        comments = try_selenium_method(url, max_comments)
    
    # Results
    if comments:
        df = pd.DataFrame(comments)
        filename = f'facebook_results_{int(time.time())}.csv'
        df.to_csv(filename, index=False)
        
        print(f"\n✅ SUCCESS! Results:")
        print(f"📊 Comments extracted: {len(comments)}")
        print(f"💾 Saved to: {filename}")
        print(f"📋 Preview:")
        for i, comment in enumerate(comments[:3]):
            print(f"   {i+1}. {comment['text'][:80]}...")
    else:
        print("\n❌ FAILED: Could not extract any comments")
        print("💡 Tips:")
        print("   - Try a different Facebook post")
        print("   - Ensure the post is public")
        print("   - Check your internet connection")
        print("   - The post might require login")

if __name__ == "__main__":
    main()