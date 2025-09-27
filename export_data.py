import pandas as pd
import json
from datetime import datetime

def export_comments(comments, base_filename='facebook_comments'):
    """Export comments to multiple formats"""
    
    if not comments:
        print("❌ No comments to export")
        return
    
    df = pd.DataFrame(comments)
    
    # CSV format
    df.to_csv(f'{base_filename}.csv', index=False, encoding='utf-8')
    
    # Excel format
    df.to_excel(f'{base_filename}.xlsx', index=False)
    
    # JSON format
    with open(f'{base_filename}.json', 'w', encoding='utf-8') as f:
        json.dump(comments, f, ensure_ascii=False, indent=2)
    
    # Text format
    with open(f'{base_filename}.txt', 'w', encoding='utf-8') as f:
        for i, comment in enumerate(comments):
            f.write(f"Comment {i+1}:\n")
            f.write(f"Text: {comment['text']}\n")
            f.write("-" * 50 + "\n")
    
    print(f"✅ Exported {len(comments)} comments to:")
    print(f"   📄 {base_filename}.csv")
    print(f"   📊 {base_filename}.xlsx")
    print(f"   📋 {base_filename}.json")
    print(f"   📝 {base_filename}.txt")

# Usage example
if __name__ == "__main__":
    sample_comments = [
        {'text': 'This is a sample comment', 'user': 'User1', 'timestamp': 'now'},
        {'text': 'Another great post!', 'user': 'User2', 'timestamp': 'recently'}
    ]
    export_comments(sample_comments)