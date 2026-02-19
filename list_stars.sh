#!/bin/bash
# GitHub Starred 项目列表工具
# 功能：列出用户所有 starred 项目，包括名称、描述、星数、语言、更新时间

set -e

echo "========================================"
echo "  GitHub Starred 项目列表"
echo "========================================"
echo ""

# 获取所有 starred 项目
echo "正在获取数据..."
gh api user/starred --paginate > starred.json 2>/dev/null

# 统计总数
total=$(cat starred.json | jq 'length')
echo "共 $total 个 starred 项目"
echo ""

# 格式化输出
cat starred.json | jq -r '.[] | "\(.full_name)|\(.description // "无")|\(.stargazers_count)|\(.language // "未知")|\(.updated_at)"' | \
while IFS='|' read -r name desc stars lang updated; do
    date=$(echo "$updated" | cut -d'T' -f1)
    
    # 处理描述中的换行和过长
    desc_clean=$(echo "$desc" | tr '\n' ' ' | cut -c1-60)
    if [ ${#desc} -gt 60 ]; then
        desc_clean="${desc_clean}..."
    fi
    
    echo "【$name】"
    echo "  描述: $desc_clean"
    echo "  ⭐ $stars | 语言: $lang | 更新: $date"
    echo ""
done

rm -f starred.json
echo "========================================"
