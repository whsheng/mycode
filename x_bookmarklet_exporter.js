/**
 * X (Twitter) 收藏导出书签工具
 * 
 * 使用方法:
 * 1. 在浏览器中登录 Twitter/X
 * 2. 进入收藏页面: https://twitter.com/i/bookmarks
 * 3. 将此代码保存为书签，点击运行
 * 4. 或复制到浏览器控制台执行
 */

(function() {
    'use strict';
    
    let bookmarks = [];
    let scrollCount = 0;
    const maxScrolls = 100; // 最多滚动次数
    
    function extractBookmarks() {
        // 查找所有推文元素
        const tweets = document.querySelectorAll('article[data-testid="tweet"]');
        
        tweets.forEach(tweet => {
            try {
                // 提取文本
                const textEl = tweet.querySelector('[data-testid="tweetText"]');
                const text = textEl ? textEl.innerText : '';
                
                // 提取作者
                const authorEl = tweet.querySelector('[data-testid="User-Names"]');
                const author = authorEl ? authorEl.innerText.split('\n')[0] : 'Unknown';
                
                // 提取链接
                const linkEl = tweet.querySelector('a[href*="/status/"]');
                const tweetId = linkEl ? linkEl.href.split('/status/')[1].split('?')[0] : '';
                const url = `https://twitter.com/i/web/status/${tweetId}`;
                
                // 提取时间
                const timeEl = tweet.querySelector('time');
                const date = timeEl ? timeEl.getAttribute('datetime') : '';
                
                // 避免重复
                if (!bookmarks.find(b => b.url === url)) {
                    bookmarks.push({
                        author: author,
                        text: text.substring(0, 200),
                        url: url,
                        date: date
                    });
                }
            } catch (e) {
                console.error('解析推文失败:', e);
            }
        });
        
        console.log(`已提取 ${bookmarks.length} 条收藏`);
    }
    
    function autoScroll() {
        return new Promise((resolve) => {
            const scrollHeight = document.body.scrollHeight;
            window.scrollTo(0, scrollHeight);
            
            setTimeout(() => {
                extractBookmarks();
                scrollCount++;
                
                if (scrollCount < maxScrolls && document.body.scrollHeight > scrollHeight) {
                    resolve(autoScroll());
                } else {
                    resolve();
                }
            }, 2000); // 等待2秒加载
        });
    }
    
    async function exportBookmarks() {
        console.log('开始导出 Twitter 收藏...');
        
        // 先提取当前可见的
        extractBookmarks();
        
        // 自动滚动加载更多
        await autoScroll();
        
        // 生成文件
        const dataStr = JSON.stringify(bookmarks, null, 2);
        const blob = new Blob([dataStr], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        
        const a = document.createElement('a');
        a.href = url;
        a.download = `twitter_bookmarks_${new Date().toISOString().split('T')[0]}.json`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        
        console.log(`导出完成！共 ${bookmarks.length} 条收藏`);
        console.log('文件已下载');
    }
    
    exportBookmarks();
})();
