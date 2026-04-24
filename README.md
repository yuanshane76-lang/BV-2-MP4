# 🎬 Bilibili视频下载工具

一个简单好用的B站视频下载工具，输入BV号即可下载MP4格式视频。

## ✨ 功能特点

- 🎯 **简单易用**：输入BV号，直接获取MP4视频
- 📹 **多种清晰度**：支持360p/480p/720p/1080p
- 🔧 **自动合并**：自动合并音视频，无需手动操作
- 🖥️ **跨平台**：支持Windows、macOS、Linux
- 🚀 **下载快速**：直连下载，带进度条显示

## 🚀 快速开始

### 环境要求

- **Python 3.7+**（必需）
- **ffmpeg**（推荐安装，体验更佳）

### 安装步骤

1. **下载本项目**
   ```bash
   git clone https://github.com/yourusername/bilibili-video-downloader.git
   cd bilibili-video-downloader
   ```

2. **安装ffmpeg**（推荐）

   **Windows：**
   ```powershell
   # 使用 winget（Windows 10/11）
   winget install ffmpeg

   # 或手动下载：https://www.gyan.dev/ffmpeg/builds/
   ```

   **macOS：**
   ```bash
   brew install ffmpeg
   ```

   **Linux：**
   ```bash
   sudo apt install ffmpeg  # Debian/Ubuntu
   sudo yum install ffmpeg  # CentOS/RHEL
   ```

## 📖 使用方法

### 方式1：命令行

```bash
# 使用默认清晰度下载（1080p）
python bilibili_downloader.py BV1xx411x7hD

# 指定清晰度下载
python bilibili_downloader.py BV1xx411x7hD 720p
```

### 方式2：Windows批处理（推荐）

```bash
# 双击运行或在cmd中执行
download.bat BV1xx411x7hD
download.bat BV1xx411x7hD 720p
```

### 如何获取BV号

1. 打开任意B站视频页面
2. 从URL中复制BV号

```
https://www.bilibili.com/video/BV1xx411x7hD
                            └──────────┘
                              这就是BV号
```

## 📋 支持的清晰度

| 清晰度 | 代码 | 说明 |
|--------|------|------|
| 360p | 16 | 低画质，文件小 |
| 480p | 32 | 中等画质 |
| 720p | 64 | 高清，推荐 |
| 1080p | 80 | 全高清，**默认** |

## 📁 输出文件

下载的视频保存在 `downloads/` 文件夹，文件名格式：
```
{视频标题}_{BV号}.mp4
```

示例：
```
downloads/
└── 有一个人前来买瓜(原视频)_BV1GQ4y1a7vC.mp4
```

## 🔧 工作原理

1. **获取视频信息** - 从B站API获取视频详情
2. **获取下载地址** - 分别获取视频流和音频流地址
3. **下载** - 带进度条显示下载进度
4. **合并** - 使用ffmpeg快速合并（不重新编码）
5. **输出** - 生成干净的MP4文件

## 🐛 常见问题

### "找不到ffmpeg"
安装ffmpeg并确保它在系统PATH中。

### "下载失败"
- 检查网络连接
- 确认BV号正确
- 尝试更换清晰度

### "合并失败"
确保ffmpeg已正确安装且可访问。

## ⚠️ 注意事项

- 本工具仅供**个人学习使用**
- 请尊重版权和B站用户协议
- 请勿将下载的视频用于商业用途
- 部分视频可能需要登录（暂不支持）

## 📄 许可证

MIT License - 自由使用和修改！

---

Made with ❤️ for Bilibili fans
