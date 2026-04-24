# BV号下载器

输入BV号，下载B站视频为MP4格式。

## ✨ 功能

- 🎯 **简单**：输入BV号，直接获取MP4
- 📹 **高清**：支持360p/480p/720p/1080p
- 🔧 **自动**：自动合并音视频
- 🖥️ **跨平台**：Windows、macOS、Linux

## 🚀 快速开始

### 需要

- **Python 3.7+**
- **ffmpeg**（推荐）

### 安装ffmpeg

**Windows：**
```powershell
winget install ffmpeg
```

**macOS：**
```bash
brew install ffmpeg
```

**Linux：**
```bash
sudo apt install ffmpeg
```

## 📖 使用

### 命令行

```bash
python bilibili_downloader.py BV1xx411x7hD
python bilibili_downloader.py BV1xx411x7hD 720p
```

### Windows批处理

```bash
download.bat BV1xx411x7hD
download.bat BV1xx411x7hD 720p
```

### 获取BV号

```
https://www.bilibili.com/video/BV1xx411x7hD
                            └──────────┘
                              BV号
```

## 📋 清晰度

| 清晰度 | 代码 |
|--------|------|
| 360p | 16 |
| 480p | 32 |
| 720p | 64 |
| 1080p | 80（默认）|

## 📁 输出

保存在 `downloads/` 文件夹：
```
{视频标题}_{BV号}.mp4
```

## ⚠️ 注意

- 仅供**个人学习使用**
- 尊重版权和B站用户协议
- 请勿用于商业用途

## 📄 许可证

MIT License
