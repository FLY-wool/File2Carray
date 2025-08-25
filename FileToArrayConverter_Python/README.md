# 🐟 文件转C数组工具

一个简洁实用的工具，用于将各种文件转换为C语言数组格式。

## 📁 文件结构

```
FileToArrayConverter_Python/
├── FileToArrayConverter.py          # 主程序源代码
├── FileToArrayConverter.spec        # PyInstaller打包配置
├── fish_icon.ico                    # 程序图标文件
├── dist/
│   └── FileToArrayConverter.exe     # 可执行程序
├── README.md                        # 项目说明
└── 🐟最终小鱼图标版本说明.md         # 详细使用说明
```

## 🚀 快速使用

### 直接运行
双击运行可执行文件：
```
dist/FileToArrayConverter.exe
```

### 从源码运行
```bash
python FileToArrayConverter.py
```

## 🔧 功能特性

- **多文件类型支持**: audio, fonts, images, text, video
- **批量转换**: 支持同时转换多个文件
- **智能命名**: 自动生成合法的C变量名
- **完整输出**: 生成.c和.h文件，包含数组信息结构
- **进度显示**: 实时显示转换进度
- **小鱼图标**: 统一的小鱼主题图标

## 📊 输出格式

生成的文件包含：
- **C文件**: 包含实际的数组数据
- **H文件**: 包含数组声明和大小定义
- **信息结构**: 便于程序中使用的数组信息表

## 🎯 使用场景

- 嵌入式开发中的资源文件转换
- 游戏开发中的资源打包
- 固件开发中的数据嵌入
- 任何需要将文件数据转为C数组的场景

## 🐟 关于图标

程序使用 `fish_icon.ico` 作为统一图标，确保在桌面、任务栏和窗口中显示一致。

---

**简洁、实用、可靠的文件转换工具** 🐟