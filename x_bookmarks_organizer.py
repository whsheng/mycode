#!/usr/bin/env python3
"""
X (Twitter) 收藏帖子整理工具
功能：解析 Twitter 导出数据，整理收藏的推文
"""

import json
import re
from datetime import datetime
from pathlib import Path

class XBookmarksOrganizer:
    def __init__(self, data_path):
        self.data_path = Path(data_path)
        self.bookmarks = []
        
    def parse_twitter_export(self):
        """解析 Twitter 数据导出文件"""
        # Twitter 导出数据通常在 like.js 或 bookmark.js
        js_files = list(self.data_path.glob('*.js'))
        
        for js_file in js_files:
            if 'like' in js_file.name.lower() or 'bookmark' in js_file.name.lower():
                print(f"解析文件: {js_file}")
                content = js_file.read_text(encoding='utf-8')
                
                # Twitter 导出格式: window.YTD.like.part0 = [ {...} ]
                # 提取 JSON 数据
                json_match = re.search(r'window\.YTD\.\w+\.part\d+\s*=\s*(\[.*?\]);', content, re.DOTALL)
                if json_match:
                    data = json.loads(json_match.group(1))
                    self.bookmarks.extend(data)
                    
        return len(self.bookmarks)
    
    def organize_by_author(self):
        """按作者分组"""
        by_author = {}
        for item in self.bookmarks:
            tweet = item.get('like', {}).get('tweet', {})
            author = tweet.get('fullText', '').split('\n')[-1] if tweet.get('fullText') else 'Unknown'
            
            if author not in by_author:
                by_author[author] = []
            by_author[author].append({
                'text': tweet.get('fullText', '')[:100] + '...',
                'created_at': tweet.get('createdAt', ''),
                'url': f"https://twitter.com/i/web/status/{tweet.get('id', '')}"
            })
        return by_author
    
    def organize_by_date(self):
        """按日期分组"""
        by_date = {}
        for item in self.bookmarks:
            tweet = item.get('like', {}).get('tweet', {})
            date_str = tweet.get('createdAt', '')[:10]  # YYYY-MM-DD
            
            if date_str not in by_date:
                by_date[date_str] = []
            by_date[date_str].append(tweet)
            
        return by_date
    
    def export_to_markdown(self, output_file='bookmarks_summary.md'):
        """导出为 Markdown 文件"""
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('# X (Twitter) 收藏整理\n\n')
            f.write(f'总计: {len(self.bookmarks)} 条收藏\n\n')
            f.write('---\n\n')
            
            # 按日期分组输出
            by_date = self.organize_by_date()
            for date in sorted(by_date.keys(), reverse=True):
                f.write(f'## {date}\n\n')
                for tweet in by_date[date][:10]:  # 每天最多显示10条
                    text = tweet.get('fullText', '')[:200].replace('\n', ' ')
                    tweet_id = tweet.get('id', '')
                    url = f"https://twitter.com/i/web/status/{tweet_id}"
                    f.write(f'- [{text}]({url})\n')
                f.write('\n')
                
        print(f"已导出到: {output_file}")

if __name__ == '__main__':
    import sys
    
    if len(sys.argv) < 2:
        print("用法: python x_bookmarks_organizer.py <twitter_export_folder>")
        print("")
        print("示例:")
        print("  python x_bookmarks_organizer.py ~/Downloads/twitter-2024-01-01")
        sys.exit(1)
        
    organizer = XBookmarksOrganizer(sys.argv[1])
    count = organizer.parse_twitter_export()
    print(f"共找到 {count} 条收藏")
    
    if count > 0:
        organizer.export_to_markdown()
        print("\n整理完成！")
