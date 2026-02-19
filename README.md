# MyCode - 日常代码和实用脚本集合

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

这是一个个人代码仓库，用于保存日常开发中创建的实用脚本、工具代码和自动化脚本。

## 🎯 仓库用途

- 📦 保存常用的自动化脚本
- 🛠️ 收集实用的开发工具
- 📝 记录日常代码片段
- 🔄 分享可复用的解决方案

## 📜 脚本说明

### 1. list_stars.sh

**功能**：列出 GitHub 用户所有 Starred 项目的详细信息

**输出信息**：
- 仓库名称
- 项目描述
- ⭐ Star 数量
- 主要编程语言
- 最后更新时间

**使用方法**：
```bash
# 确保已安装 GitHub CLI 并登录
gh auth status

# 运行脚本
bash list_stars.sh
```

**依赖**：
- [GitHub CLI](https://cli.github.com/) (gh)
- jq (JSON 处理工具)

---

### 2. delete_forks_interactive.sh

**功能**：交互式批量删除 GitHub Fork 项目

**特点**：
- ✅ 逐个显示 fork 项目信息
- ✅ 交互式确认（输入 'yes' 删除，其他跳过）
- ✅ 支持随时中断 (Ctrl+C)
- ✅ 删除后统计报告

**使用方法**：
```bash
# 确保已安装 GitHub CLI 并登录
gh auth login

# 运行脚本
bash delete_forks_interactive.sh

# 按提示输入 'yes' 确认删除，或直接回车跳过
```

**⚠️ 注意事项**：
- 删除操作不可逆，请谨慎使用
- 建议先运行 `gh repo list --fork` 查看将要删除的项目
- 脚本会从 `/dev/tty` 读取输入，避免管道问题

**依赖**：
- [GitHub CLI](https://cli.github.com/) (gh)

---

## 🚀 快速开始

1. **克隆仓库**
   ```bash
   git clone https://github.com/whsheng/mycode.git
   cd mycode
   ```

2. **设置执行权限**（可选）
   ```bash
   chmod +x *.sh
   ```

3. **运行脚本**
   ```bash
   ./list_stars.sh
   ./delete_forks_interactive.sh
   ```

## 📋 环境要求

- macOS / Linux
- [GitHub CLI](https://cli.github.com/) 已安装并认证
- Bash 4.0+

## 🤝 贡献

这是一个个人代码仓库，但欢迎提交 Issue 或 PR 建议改进。

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

---

**Author**: [@whsheng](https://github.com/whsheng)
**Created**: 2026-02-18
