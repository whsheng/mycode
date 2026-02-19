#!/bin/bash
# 交互式删除 GitHub Fork 项目工具
# 功能：逐个显示 fork 项目，等待用户确认后删除

set -e

echo "========================================"
echo "  批量删除 Fork 项目（交互式）"
echo "========================================"
echo ""

# 先获取所有 fork 项目信息保存到临时文件
echo "正在获取项目列表..."
gh repo list --fork --limit 100 --json name,description,updatedAt -q '.[] | "\(.name)|\(.description // "无")|\(.updatedAt)"' > forks_list.txt

total=$(wc -l < forks_list.txt)
echo "共找到 $total 个 fork 项目待删除"
echo ""
echo "每个项目会依次显示，输入 'yes' 确认删除，输入其他跳过"
echo "按 Ctrl+C 可随时中断"
echo ""
echo "========================================"
echo ""

# 初始化计数器
deleted=0
skipped=0
current=0

# 从文件读取，避免管道问题
while IFS='|' read -r name description updatedAt; do
    current=$((current + 1))
    
    # 格式化时间
    update_date=$(echo "$updatedAt" | cut -d'T' -f1)
    
    echo ""
    echo "【第 $current/$total 个项目】"
    echo "  仓库名: $name"
    echo "  描述: $description"
    echo "  最后更新: $update_date"
    echo ""
    
    # 从 /dev/tty 读取用户输入（修复管道问题）
    read -p "输入 'yes' 删除此项目，其他跳过: " confirm < /dev/tty
    
    if [ "$confirm" = "yes" ]; then
        echo "  正在删除 $name ..."
        gh repo delete "$name" --yes
        if [ $? -eq 0 ]; then
            echo "  ✓ 已删除 $name"
            deleted=$((deleted + 1))
        else
            echo "  ✗ 删除失败 $name"
        fi
    else
        echo "  已跳过 $name"
        skipped=$((skipped + 1))
    fi
    
    echo "----------------------------------------"
    sleep 0.2
    
done < forks_list.txt

# 清理临时文件
rm -f forks_list.txt

echo ""
echo "========================================"
echo "  删除完成"
echo "========================================"
echo "  成功删除: $deleted 个"
echo "  跳过/保留: $skipped 个"
echo "  总计: $total 个"
echo ""
