# 飘天 RSS - GitHub Pages 部署指南

## 快速部署（3分钟）

### 1. 创建 GitHub 仓库
1. 访问 https://github.com/new
2. 仓库名: `piaotia-rss` (或其他名称)
3. 设为 Public
4. 点击 "Create repository"

### 2. 推送文件
在本地目录运行:

```bash
git init
git add piaotia_rss.xml
git commit -m "初始 RSS 文件"
git branch -M main
git remote add origin https://github.com/你的用户名/piaotia-rss.git
git push -u origin main
```

### 3. 启用 GitHub Pages
1. 进入仓库 Settings → Pages
2. Source 选择: Deploy from a branch
3. Branch 选择: main / (root)
4. 点击 Save

### 4. 获取订阅链接
等待 1-2 分钟后，访问:
```
https://你的用户名.github.io/piaotia-rss/piaotia_rss.xml
```

## 自动更新方案

### 方案 A: 手动更新
```bash
# 更新 RSS
python piaotia_rss_generator.py

# 提交到 GitHub
git add *.xml
git commit -m "更新 RSS"
git push
```

### 方案 B: 自动提交脚本
创建 `auto_update_and_push.bat`:
```batch
@echo off
python piaotia_rss_generator.py
git add *.xml
git commit -m "自动更新 RSS - %date% %time%"
git push
```

## 优点
✅ 免费托管
✅ 全球可访问
✅ 自动 HTTPS
✅ 可被任何 RSS 阅读器订阅
✅ 永久在线（即使你电脑关机）

## 示例链接
部署后您的订阅链接将是:
```
https://你的用户名.github.io/piaotia-rss/piaotia_rss.xml
```