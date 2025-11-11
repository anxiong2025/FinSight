# Requirements Document

## Introduction

本项目是一个基于金融领域的 RAG（Retrieval-Augmented Generation）学习系统，使用 SEC 10-K 财报数据集。系统采用 FastAPI 后端和 Next.js 前端，核心聚焦于文档嵌入、向量存储、检索和 LLM 生成的完整 RAG 流程。项目采用迭代开发方式，优先搭建基础环境和核心功能，再逐步扩展前端交互能力。

## Glossary

- **RAG System**: Retrieval-Augmented Generation 系统，通过检索相关文档片段来增强大语言模型的生成能力
- **Backend API**: 基于 FastAPI 构建的后端服务，处理文档处理、向量化、检索和 LLM 调用
- **Frontend App**: 基于 Next.js + TypeScript + Tailwind CSS + shadcn/ui 构建的前端应用
- **Vector Database**: Milvus 向量数据库，用于存储和检索文档嵌入向量
- **Document Processor**: 文档处理器，负责解析和分块 SEC 10-K 财报文档
- **Embedding Service**: 嵌入服务，将文本转换为向量表示
- **Query Engine**: 查询引擎，处理用户查询并返回相关结果
- **UV Package Manager**: Python 包管理工具，用于管理项目依赖

## Requirements

### Requirement 1: 项目环境搭建

**User Story:** 作为开发者，我希望快速搭建项目的基础环境和目录结构，以便开始核心功能开发

#### Acceptance Criteria

1. WHEN 项目初始化时，THE Backend API SHALL 使用 UV Package Manager 创建 Python 虚拟环境并安装 FastAPI 核心依赖
2. WHEN 项目初始化时，THE Frontend App SHALL 创建 Next.js 项目骨架并配置 TypeScript、Tailwind CSS 和 shadcn/ui
3. THE Backend API SHALL 采用轻量级企业级目录结构，包含 api、services、models、utils 等模块
4. THE Frontend App SHALL 创建基础页面结构和路由配置
5. WHEN 环境搭建完成后，THE Backend API SHALL 提供健康检查端点以验证服务运行状态

### Requirement 2: 文档数据加载

**User Story:** 作为系统管理员，我希望能够从 Hugging Face 加载 SEC 10-K 数据集，以便为 RAG 系统提供数据源

#### Acceptance Criteria

1. WHEN 数据加载请求触发时，THE Document Processor SHALL 从 Hugging Face 下载 sec-api/sec-10k 数据集
2. THE Document Processor SHALL 解析 SEC 10-K 文档的文本内容和元数据
3. WHEN 文档内容超过最大长度限制时，THE Document Processor SHALL 将文档分割为固定大小的文本块
4. THE Document Processor SHALL 为每个文档块生成唯一标识符和元数据标签
5. THE Backend API SHALL 提供 API 端点以触发和监控数据加载进度

### Requirement 3: 文档向量化和存储

**User Story:** 作为系统，我需要将文档转换为向量并存储到 Milvus，以便后续进行语义检索

#### Acceptance Criteria

1. WHEN 文档块准备就绪时，THE Embedding Service SHALL 使用预训练模型将文本转换为向量表示
2. THE Vector Database SHALL 建立 Milvus 连接并创建文档向量集合
3. WHEN 向量生成完成时，THE Vector Database SHALL 将向量和元数据批量插入 Milvus 集合
4. THE Vector Database SHALL 为向量集合创建索引以优化检索性能
5. THE Backend API SHALL 提供 API 端点以查询向量存储状态和统计信息

### Requirement 4: 语义检索功能

**User Story:** 作为用户，我希望能够输入自然语言查询，系统返回最相关的文档片段，以便获取精准的财报信息

#### Acceptance Criteria

1. WHEN 用户提交查询时，THE Query Engine SHALL 将查询文本转换为向量表示
2. THE Query Engine SHALL 在 Milvus 中执行向量相似度搜索并返回 Top-K 最相关文档块
3. THE Query Engine SHALL 返回文档块的原始文本、相似度分数和元数据
4. WHEN 检索结果为空时，THE Query Engine SHALL 返回友好的提示信息
5. THE Backend API SHALL 提供 RESTful API 端点接收查询请求并返回检索结果

### Requirement 5: LLM 增强生成

**User Story:** 作为用户，我希望系统基于检索到的文档片段生成准确的回答，以便理解复杂的财报内容

#### Acceptance Criteria

1. WHEN 检索结果返回时，THE Query Engine SHALL 将检索到的文档片段作为上下文传递给 LLM
2. THE Query Engine SHALL 构建包含用户查询和检索上下文的提示词模板
3. THE Query Engine SHALL 调用 LLM API 生成基于上下文的回答
4. THE Query Engine SHALL 返回生成的回答、引用的文档片段和相关元数据
5. WHEN LLM 调用失败时，THE Query Engine SHALL 返回错误信息并提供降级方案（仅返回检索结果）

### Requirement 6: 基础前端交互界面

**User Story:** 作为用户，我希望通过简洁的 Web 界面与 RAG 系统交互，以便方便地查询和查看结果

#### Acceptance Criteria

1. THE Frontend App SHALL 提供查询输入框和提交按钮
2. WHEN 用户提交查询时，THE Frontend App SHALL 调用 Backend API 并显示加载状态
3. THE Frontend App SHALL 展示 LLM 生成的回答和引用的文档片段
4. THE Frontend App SHALL 提供数据加载状态页面以监控文档处理进度
5. THE Frontend App SHALL 提供系统统计页面显示已索引文档数量和向量数据库状态

### Requirement 7: 高级查询功能

**User Story:** 作为用户，我希望能够使用过滤条件和历史记录功能，以便更精准地查询和管理查询历史

#### Acceptance Criteria

1. THE Frontend App SHALL 提供元数据过滤选项（如公司名称、年份、文档类型）
2. WHEN 用户应用过滤条件时，THE Query Engine SHALL 在向量检索时应用元数据过滤
3. THE Frontend App SHALL 保存用户的查询历史记录到本地存储
4. THE Frontend App SHALL 提供查询历史页面展示过往查询和结果
5. WHEN 用户点击历史记录时，THE Frontend App SHALL 重新加载该查询的结果

### Requirement 8: 文档管理功能

**User Story:** 作为系统管理员，我希望能够管理已索引的文档，以便维护和更新数据集

#### Acceptance Criteria

1. THE Frontend App SHALL 提供文档列表页面展示已索引的文档及其元数据
2. THE Backend API SHALL 提供 API 端点以查询、删除和重新索引特定文档
3. WHEN 管理员删除文档时，THE Vector Database SHALL 从 Milvus 中移除对应的向量数据
4. THE Frontend App SHALL 提供批量操作功能以管理多个文档
5. THE Backend API SHALL 记录文档管理操作日志

## 版本规划

### Phase 0: 环境搭建（优先级：最高）
- 搭建后端 FastAPI 项目结构（使用 UV）
- 搭建前端 Next.js 基础框架
- 配置开发环境和工具链
- 实现健康检查端点
- **目标**: 确保开发环境就绪，前后端能够基本通信

### Phase 1: 核心 RAG 流程（优先级：高）
- 实现文档加载和处理（Requirement 2）
- 实现文档向量化和 Milvus 存储（Requirement 3）
- 实现基础语义检索（Requirement 4）
- 实现 LLM 增强生成（Requirement 5）
- 创建简单的前端查询界面验证流程
- **目标**: 完成端到端的 RAG 核心功能，能够从查询到生成回答

### Phase 2: 基础前端功能（优先级：中）
- 完善查询界面 UI/UX（Requirement 6）
- 实现数据加载状态监控页面
- 实现系统统计页面
- 优化响应展示和交互体验
- **目标**: 提供完整的基础用户交互界面

### Phase 3: 高级功能（优先级：中低）
- 实现高级查询和过滤功能（Requirement 7）
- 实现查询历史记录功能
- 实现文档管理功能（Requirement 8）
- **目标**: 增强系统的可用性和管理能力

### Phase 4: 优化和扩展（优先级：低）
- 性能优化（缓存、批处理等）
- 错误处理和日志完善
- 文档和部署指南
- **目标**: 提升系统稳定性和可维护性
