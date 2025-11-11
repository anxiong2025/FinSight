# FinSight

<div align="center">

**Financial RAG System for SEC 10-K Analysis**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Next.js](https://img.shields.io/badge/Next.js-14+-black.svg)](https://nextjs.org/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[English](#english) | [中文](#中文)

</div>

---

## 中文

### 项目简介

FinSight 是一个开源的金融文档智能分析系统，基于 RAG (Retrieval-Augmented Generation) 技术，专注于 SEC 10-K 财报的智能检索和分析。

**核心特性：**
- 🚀 基于向量数据库的高效语义检索
- 🤖 集成 LLM 的智能问答系统
- 📊 支持 SEC 10-K 财报数据集
- 🎨 现代化的 Web 用户界面
- 🔧 轻量级企业级架构设计
- 📦 完整的开发和部署文档

### 技术栈

**后端:**
- Python 3.11+
- FastAPI
- UV (包管理)
- Milvus (向量数据库)
- Sentence Transformers (文本嵌入)
- OpenAI API (LLM)

**前端:**
- TypeScript
- Next.js 14+ (App Router)
- Tailwind CSS
- shadcn/ui

## 项目结构

```
FinSight/
├── backend/              # FastAPI 后端
│   ├── src/
│   │   └── finsight/    # Python 包
│   │       ├── api/     # API 路由
│   │       ├── services/# 业务逻辑
│   │       ├── models/  # 数据模型
│   │       ├── schemas/ # Pydantic schemas
│   │       └── utils/   # 工具函数
│   └── pyproject.toml
├── frontend/            # Next.js 前端
│   ├── app/            # Next.js App Router
│   ├── components/     # React 组件
│   └── lib/            # 工具库
└── .kiro/              # Kiro specs
```

## 快速开始

### 前置要求

- Python 3.11+
- Node.js 18+
- UV (Python 包管理器)
- Docker (用于 Milvus)

### 安装 UV

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# 或使用 pip
pip install uv
```

### 后端设置

```bash
cd backend

# 安装依赖
uv sync

# 复制环境变量文件
cp .env.example .env

# 编辑 .env 文件，添加你的 OpenAI API Key
# OPENAI_API_KEY=your-api-key-here

# 启动开发服务器
uv run uvicorn finsight.main:app --reload
```

后端将运行在 http://localhost:8000

API 文档: http://localhost:8000/docs

### 前端设置

```bash
cd frontend

# 安装依赖
npm install

# 复制环境变量文件
cp .env.local.example .env.local

# 启动开发服务器
npm run dev
```

前端将运行在 http://localhost:3000

### 启动 Milvus

```bash
# 使用 Docker Compose 启动 Milvus
docker-compose up -d milvus
```

## 开发路线图

### Phase 0: 环境搭建 ✅
- [x] 后端项目初始化
- [x] 前端项目初始化
- [x] 基础配置

### Phase 1: 核心 RAG 流程 (进行中)
- [ ] Milvus 集成
- [ ] 文档加载和处理
- [ ] 向量化和存储
- [ ] 语义检索
- [ ] LLM 增强生成

### Phase 2: 基础前端功能
- [ ] 查询界面
- [ ] 数据加载页面
- [ ] 统计页面

### Phase 3: 高级功能
- [ ] 查询过滤
- [ ] 历史记录
- [ ] 文档管理

## 核心功能

1. **文档加载**: 从 Hugging Face 加载 SEC 10-K 数据集
2. **智能检索**: 基于语义相似度的文档检索
3. **AI 问答**: 使用 LLM 生成基于上下文的回答
4. **可视化界面**: 现代化的 Web 界面

## 贡献指南

我们欢迎所有形式的贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详细信息。

### 如何贡献

1. Fork 本项目
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交你的修改 (`git commit -m 'feat: Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启一个 Pull Request

### 贡献者

感谢所有为这个项目做出贡献的开发者！

## 社区

- 💬 [GitHub Discussions](https://github.com/your-username/FinSight/discussions) - 提问和讨论
- 🐛 [GitHub Issues](https://github.com/your-username/FinSight/issues) - 报告 Bug 和功能请求
- 📖 [Documentation](https://github.com/your-username/FinSight/wiki) - 项目文档

## 行为准则

请阅读我们的 [行为准则](CODE_OF_CONDUCT.md)，了解我们对社区成员的期望。

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 致谢

- [FastAPI](https://fastapi.tiangolo.com/) - 现代化的 Python Web 框架
- [Next.js](https://nextjs.org/) - React 框架
- [Milvus](https://milvus.io/) - 开源向量数据库
- [Hugging Face](https://huggingface.co/) - 数据集和模型
- [shadcn/ui](https://ui.shadcn.com/) - UI 组件库

## Star History

如果这个项目对你有帮助，请给我们一个 ⭐️！

---

## English

### Introduction

FinSight is an open-source financial document analysis system based on RAG (Retrieval-Augmented Generation) technology, focusing on intelligent retrieval and analysis of SEC 10-K filings.

**Key Features:**
- 🚀 Efficient semantic search with vector database
- 🤖 Intelligent Q&A system powered by LLM
- 📊 Support for SEC 10-K filings dataset
- 🎨 Modern web user interface
- 🔧 Lightweight enterprise-grade architecture
- 📦 Complete development and deployment documentation

### Tech Stack

**Backend:**
- Python 3.11+
- FastAPI
- UV (Package Manager)
- Milvus (Vector Database)
- Sentence Transformers (Text Embedding)
- OpenAI API (LLM)

**Frontend:**
- TypeScript
- Next.js 14+ (App Router)
- Tailwind CSS
- shadcn/ui

### Quick Start

See the [中文](#快速开始) section above for detailed setup instructions.

### Contributing

We welcome all contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details.

### License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
