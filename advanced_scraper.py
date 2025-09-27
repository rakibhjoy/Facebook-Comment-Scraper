from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
import pandas as pd
import os

class AdvancedFacebookScraper:
    def __init__(self):
        self.driver = None
        self.setup_driver()
    
    def setup_driver(self):
        """Setup Chrome browser with options"""
        print("🛠️ Setting up browser...")
        chrome_options = Options()
        
        # Options for better performance
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-blink-features=AutomationControlled')
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Remove headless option for debugging
        # chrome_options.add_argument('--headless')  # Uncomment later
        
        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        print("✅ Browser setup complete!")
    
    def scrape_comments(self, post_url, max_comments=50):
        """Main scraping function"""
        try:
            print(f"🌐 Navigating to: {post_url}")
            self.driver.get(post_url)
            
            # Wait for page to load
            time.sleep(5)
            
            print("🔍 Looking for comments...")
            comments = []
            
            # Multiple strategies to find comments
            comment_selectors = [
                "//div[contains(@class, 'comment')]",
                "//div[contains(@data-testid, 'comment')]",
                "//div[contains(@role, 'article')]",
                "//div[contains(text(), 'Comment')]/ancestor::div[1]"
            ]
            
            for selector in comment_selectors:
                try:
                    comment_elements = WebDriverWait(self.driver, 10).until(
                        EC.presence_of_all_elements_located((By.XPATH, selector))
                    )
                    if comment_elements:
                        print(f"✅ Found {len(comment_elements)} comments using: {selector}")
                        break
                except:
                    continue
            
            if not comment_elements:
                print("❌ No comments found with standard selectors. Trying alternative method...")
                # Alternative: Look for any divs with text content
                comment_elements = self.driver.find_elements(By.XPATH, "//div[string-length(text()) > 10]")
            
            # Extract comments
            for i, element in enumerate(comment_elements[:max_comments]):
                try:
                    comment_text = element.text.strip()
                    if comment_text and len(comment_text) > 10:  # Filter meaningful content
                        comments.append({
                            'comment_id': i + 1,
                            'text': comment_text,
                            'user': 'Extracted from element',
                            'timestamp': 'Unknown'
                        })
                        print(f"📝 Comment {i+1}: {comment_text[:80]}...")
                except Exception as e:
                    print(f"⚠️ Error extracting comment {i+1}: {e}")
                
                time.sleep(0.5)  # Be gentle
            
            return comments
            
        except Exception as e:
            print(f"❌ Scraping error: {e}")
            return []
    
    def take_screenshot(self, filename='facebook_page.png'):
        """Take screenshot for debugging"""
        self.driver.save_screenshot(filename)
        print(f"📸 Screenshot saved as {filename}")
    
    def close(self):
        """Close the browser"""
        if self.driver:
            self.driver.quit()
            print("🔚 Browser closed.")

def main():
    print("🚀 ADVANCED FACEBOOK COMMENT SCRAPER")
    print("=" * 50)
    
    # Get user input
    post_url = input("Enter Facebook post URL: ")
    max_comments = int(input("Maximum comments to scrape (default 50): ") or "50")
    
    # Initialize scraper
    scraper = AdvancedFacebookScraper()
    
    try:
        # Scrape comments
        comments = scraper.scrape_comments(post_url, max_comments)
        
        # Take screenshot for debugging
        scraper.take_screenshot()
        
        if comments:
            # Save results
            df = pd.DataFrame(comments)
            
            # Multiple formats
            df.to_csv('facebook_comments_advanced.csv', index=False)
            df.to_excel('facebook_comments_advanced.xlsx', index=False)
            
            print(f"\n✅ SUCCESS! Saved {len(comments)} comments to:")
            print("   - facebook_comments_advanced.csv")
            print("   - facebook_comments_advanced.xlsx")
            
            # Show preview
            print("\n📊 COMMENT PREVIEW:")
            for i, comment in enumerate(comments[:5]):
                print(f"{i+1}. {comment['text'][:100]}...")
        else:
            print("❌ No comments were extracted.")
            
    except Exception as e:
        print(f"💥 Critical error: {e}")
    
    finally:
        # Always close the browser
        input("Press Enter to close the browser...")
        scraper.close()

if __name__ == "__main__":
    main()