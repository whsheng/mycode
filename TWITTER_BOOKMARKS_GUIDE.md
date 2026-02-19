# X (Twitter) 收藏帖子整理指南

本指南介绍如何导出和整理 Twitter/X 上的收藏帖子。

## 📦 工具清单

| 工具 | 用途 | 适用场景 |
|------|------|----------|
| `x_bookmarks_organizer.py` | 解析官方导出的数据 | 完整备份 |
| `x_bookmarklet_exporter.js` | 浏览器快速导出 | 快速获取 |

---

## 方案一：官方数据导出（推荐完整备份）

### 1. 申请数据导出

1. 登录 [Twitter/X](https://twitter.com)
2. **Settings and privacy** → **Your account** → **Download an archive of your data**
3. 点击 **Request archive**
4. 等待邮件通知（通常 24-48 小时）

### 2. 下载并解压

下载的压缩包结构：
```
twitter-YYYY-MM-DD-xxxxxx/
├── assets/
├── data/
│   ├── like.js              # 点赞的推文
│   ├── bookmark.js          # 收藏的推文 (新功能)
│   └── ...
└── Your archive.html
```

### 3. 使用脚本整理

```bash
python3 x_bookmarks_organizer.py ~/Downloads/twitter-2024-01-01-xxxxxx
```

输出文件 `bookmarks_summary.md`：
```markdown
# X (Twitter) 收藏整理

总计: 1,234 条收藏

---

## 2024-01-15

- [这条推文介绍了 AI 工具...](https://twitter.com/i/web/status/1234567890)
- [另一个有趣的分享...](https://twitter.com/i/web/status/0987654321)

## 2024-01-14

...
```

---

## 方案二：浏览器快速导出（立即可用）

### 使用方法

#### 方法 A: 书签工具（推荐）

1. 创建新书签，URL 填入以下代码（去除换行）：

```javascript
javascript:(function(){let bookmarks=[],scrollCount=0;function extract(){document.querySelectorAll('article[data-testid="tweet"]').forEach(t=>{try{let txt=t.querySelector('[data-testid="tweetText"]')?.innerText||'',auth=t.querySelector('[data-testid="User-Names"]')?.innerText.split('\n')[0]||'Unknown',link=t.querySelector('a[href*="/status/"]'),id=link?link.href.split('/status/')[1].split('?')[0]:'',url=`https://twitter.com/i/web/status/${id}`;bookmarks.find(b=>b.url===url)||bookmarks.push({author:auth,text:txt.substring(0,200),url:url})}catch(e){}});console.log(`已提取 ${bookmarks.length} 条`)}async function scroll(){return new Promise(r=>{let h=document.body.scrollHeight;window.scrollTo(0,h),setTimeout(()=>{extract(),++scrollCount<50&&document.body.scrollHeight>h?r(scroll()):r()},2000)})}async function exp(){console.log('开始导出...'),extract(),await scroll();let data=JSON.stringify(bookmarks,null,2),blob=new Blob([data],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url,a.download=`twitter_bookmarks_${new Date().toISOString().split('T')[0]}.json`,document.body.appendChild(a),a.click(),document.body.removeChild(a),console.log(`完成！共 ${bookmarks.length} 条`)}exp();})();
```

2. 登录 Twitter，进入 [收藏页面](https://twitter.com/i/bookmarks)
3. 点击书签，自动滚动并导出为 JSON 文件

#### 方法 B: 控制台执行

1. 打开 Twitter 收藏页面
2. 按 `F12` 打开开发者工具 → Console
3. 复制 `x_bookmarklet_exporter.js` 完整代码粘贴执行
4. 等待自动滚动完成，JSON 文件自动下载

---

## 方案三：整理导出数据

导出 JSON 后，可以进一步分类整理：

```python
import json

# 读取导出数据
with open('twitter_bookmarks_2024-01-15.json') as f:
    bookmarks = json.load(f)

# 按关键词分类
ai_bookmarks = [b for b in bookmarks if 'AI' in b['text'] or '人工智能' in b['text']]
tech_bookmarks = [b for b in bookmarks if any(kw in b['text'] for kw in ['Python', 'JavaScript', '编程'])]

# 保存分类结果
with open('ai_bookmarks.json', 'w') as f:
    json.dump(ai_bookmarks, f, ensure_ascii=False, indent=2)
```

---

## 📊 数据字段说明

导出的每条收藏包含：

| 字段 | 说明 |
|------|------|
| `author` | 推文作者 |
| `text` | 推文内容（截断） |
| `url` | 推文链接 |
| `date` | 发布时间（ISO 8601） |

---

## 🔧 进阶用法

### 导入到 Notion

使用 Notion API 将收藏导入数据库：

```python
from notion_client import Client

notion = Client(auth="your_notion_token")
# 创建页面...
```

### 生成静态网站

使用 Hugo/MkDocs 生成个人知识库：

```bash
# 转换 Markdown 为静态站点
hugo new site my-twitter-wiki
cp bookmarks_summary.md my-twitter-wiki/content/
```

---

## ⚠️ 注意事项

1. **Rate Limit**: 浏览器导出时避免频繁操作，防止账号受限
2. **隐私**: 导出的数据包含敏感信息，妥善保管
3. **完整性**: 书签工具只能导出当前可见的收藏，官方导出更完整
4. **API 方案**: 如需定期自动同步，可申请 Twitter Developer Account 使用 API

---

## 📚 相关资源

- [Twitter API Documentation](https://developer.twitter.com/en/docs/twitter-api)
- [Notion API](https://developers.notion.com/)
- [GitHub CLI](https://cli.github.com/) (用于发布整理结果)
