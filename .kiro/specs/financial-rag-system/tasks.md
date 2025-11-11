# Implementation Plan

## Phase 0: 环境搭建

- [x] 1. 初始化后端项目结构
  - 使用 UV 创建 Python 项目，配置 pyproject.toml
  - 创建 src/financial_rag 目录结构（api, services, models, schemas, utils）
  - 安装 FastAPI、Uvicorn、Pydantic 等核心依赖
  - 创建 main.py 入口文件和基础 FastAPI 应用
  - 创建 config.py 配置管理模块
  - _Requirements: 1.1, 1.3_

- [x] 2. 实现健康检查端点
  - 在 api/health.py 中创建 GET /health 端点
  - 返回服务状态和版本信息
  - 在 main.py 中注册健康检查路由
  - _Requirements: 1.5_

- [ ] 3. 初始化前端项目结构
  - 使用 create-next-app 创建 Next.js 项目（TypeScript + App Router）
  - 安装和配置 Tailwind CSS
  - 初始化 shadcn/ui（安装 button, card, input 等基础组件）
  - 创建基础目录结构（app, components, lib, hooks）
  - 创建 lib/api-client.ts API 客户端工具
  - _Requirements: 1.2, 1.4_

- [x] 4. 配置开发环境
  - 创建后端 .env.example 文件，定义环境变量模板
  - 创建前端 .env.local.example 文件
  - 配置 FastAPI CORS 中间件，允许前端跨域请求
  - 创建 README.md 包含项目启动说明
  - _Requirements: 1.1, 1.2_

- [ ] 5. 验证前后端通信
  - 在前端创建简单的首页，调用后端健康检查端点
  - 显示后端服务状态
  - 验证开发环境配置正确
  - _Requirements: 1.5_

## Phase 1: 核心 RAG 流程

- [ ] 6. 搭建 Milvus 环境
  - 创建 docker-compose.yml 配置 Milvus standalone
  - 启动 Milvus 服务并验证连接
  - 安装 pymilvus 依赖
  - _Requirements: 3.2_

- [ ] 7. 实现 Vector Store 服务
  - 在 services/vector_store.py 中创建 VectorStore 类
  - 实现 Milvus 连接管理（__init__, connect, disconnect）
  - 实现 create_collection 方法，定义 collection schema（id, vector, text, doc_id, company, year, chunk_index, metadata）
  - 实现 insert_vectors 批量插入方法
  - 实现 search 向量检索方法（支持 top_k 和元数据过滤）
  - 实现 get_collection_stats 统计方法
  - _Requirements: 3.2, 3.3, 3.4_

- [ ] 8. 实现 Embedding Service
  - 在 services/embedding_service.py 中创建 EmbeddingService 类
  - 使用 sentence-transformers 加载 all-MiniLM-L6-v2 模型
  - 实现 embed_text 单文本向量化方法
  - 实现 embed_batch 批量向量化方法（batch_size=32）
  - 实现 get_embedding_dimension 获取向量维度
  - _Requirements: 3.1_

- [ ] 9. 实现 Document Processor 服务
  - 在 services/document_processor.py 中创建 DocumentProcessor 类
  - 实现 load_dataset 方法，从 Hugging Face 加载 sec-api/sec-10k 数据集
  - 实现 parse_document 方法，解析文档字段（company, year, text, metadata）
  - 实现 chunk_text 方法，使用滑动窗口分块（chunk_size=512, overlap=50）
  - 实现 process_batch 方法，批量处理文档并生成 DocumentChunk 对象
  - _Requirements: 2.1, 2.2, 2.3, 2.4_

- [ ] 10. 实现文档加载和索引流程
  - 在 models/document.py 中定义 Document 和 DocumentChunk 数据类
  - 在 schemas/document.py 中定义 Pydantic schemas
  - 在 api/documents.py 中创建 POST /api/documents/load 端点
  - 使用 BackgroundTasks 异步处理文档加载
  - 流程：加载数据集 → 解析文档 → 分块 → 向量化 → 插入 Milvus
  - 实现任务状态跟踪（使用内存字典或简单的状态管理）
  - 创建 GET /api/documents/load/{task_id} 端点查询加载进度
  - _Requirements: 2.1, 2.2, 2.3, 2.4, 2.5, 3.1, 3.3_

- [ ] 11. 实现 LLM Service
  - 在 services/llm_service.py 中创建 LLMService 类
  - 支持 OpenAI API 调用（使用 openai 库）
  - 实现 generate 方法，接收 prompt 并返回生成文本
  - 定义 PROMPT_TEMPLATE 模板，包含 context 和 question 占位符
  - 实现错误处理和重试逻辑
  - _Requirements: 5.2, 5.3_

- [ ] 12. 实现 Query Engine 服务
  - 在 services/query_engine.py 中创建 QueryEngine 类
  - 注入 EmbeddingService, VectorStore, LLMService 依赖
  - 实现 search 方法：查询向量化 → Milvus 检索 → 返回结果
  - 实现 query_with_llm 方法：检索 → 构建上下文 → 调用 LLM → 返回回答
  - 实现 _build_context 方法，将检索结果拼接为上下文字符串
  - 实现 _build_prompt 方法，使用模板构建完整 prompt
  - _Requirements: 4.1, 4.2, 4.3, 5.1, 5.2, 5.4_

- [ ] 13. 实现查询 API 端点
  - 在 models/query.py 和 schemas/query.py 中定义查询相关模型
  - 在 api/query.py 中创建 POST /api/query 端点
  - 接收 QueryRequest（query, top_k, filters, use_llm）
  - 调用 QueryEngine 执行查询
  - 返回 QueryResponse（answer, sources, query_time_ms）
  - 实现错误处理和降级逻辑（LLM 失败时仅返回检索结果）
  - _Requirements: 4.3, 4.4, 4.5, 5.4, 5.5_

- [ ] 14. 创建前端查询界面验证流程
  - 在 components/query-form.tsx 中创建查询表单组件（输入框 + 提交按钮）
  - 在 components/result-display.tsx 中创建结果展示组件（回答 + 来源文档）
  - 在 app/page.tsx 中组合查询表单和结果展示
  - 在 lib/api-client.ts 中实现 submitQuery 方法调用后端 API
  - 使用 React Query 管理查询状态（loading, error, data）
  - 显示加载状态和错误提示
  - _Requirements: 6.1, 6.2, 6.3_

- [ ] 15. 端到端测试核心 RAG 流程
  - 启动后端和前端服务
  - 通过 API 加载少量测试数据（max_docs=10）
  - 在前端输入测试查询（如 "What is Apple's revenue?"）
  - 验证完整流程：查询 → 向量化 → 检索 → LLM 生成 → 前端展示
  - 检查返回结果的准确性和引用来源
  - _Requirements: 2.5, 4.5, 5.4, 6.3_

## Phase 2: 基础前端功能

- [ ] 16. 实现统计 API 端点
  - 在 api/stats.py 中创建 GET /api/stats 端点
  - 调用 VectorStore.get_collection_stats 获取 Milvus 统计信息
  - 返回总文档数、总块数、向量维度、索引大小等信息
  - _Requirements: 3.5_

- [ ] 17. 创建统计页面
  - 在 app/stats/page.tsx 中创建统计页面
  - 在 components/stats-card.tsx 中创建统计卡片组件
  - 使用 shadcn/ui 的 Card 组件展示统计数据
  - 在 hooks/use-stats.ts 中创建自定义 Hook 获取统计数据
  - 显示已索引文档数、向量数、数据库状态等信息
  - _Requirements: 6.5_

- [ ] 18. 创建数据加载状态页面
  - 在 app/loading/page.tsx 中创建数据加载页面
  - 创建触发数据加载的表单（输入 max_docs 参数）
  - 调用 POST /api/documents/load 启动加载任务
  - 轮询 GET /api/documents/load/{task_id} 获取进度
  - 使用进度条组件展示加载进度（已处理/总数）
  - 显示加载状态（processing, completed, failed）
  - _Requirements: 2.5, 6.4_

- [ ] 19. 优化查询界面 UI/UX
  - 使用 shadcn/ui 组件美化查询表单（Input, Button, Card）
  - 添加查询示例提示（placeholder 或示例按钮）
  - 优化结果展示布局（回答区域 + 来源列表）
  - 为来源文档添加元数据展示（公司、年份、相似度分数）
  - 添加复制回答按钮
  - 实现响应式设计（移动端适配）
  - _Requirements: 6.1, 6.2, 6.3_

- [ ] 20. 创建导航和布局
  - 在 app/layout.tsx 中创建全局布局
  - 添加顶部导航栏（Logo + 页面链接）
  - 创建导航链接：首页（查询）、数据加载、统计、历史、文档管理
  - 使用 Tailwind CSS 实现响应式导航
  - 添加页面标题和描述
  - _Requirements: 6.1, 6.4, 6.5_

## Phase 3: 高级功能

- [ ] 21. 实现查询过滤功能
  - 在 QueryRequest schema 中完善 filters 字段定义
  - 在前端查询表单中添加过滤选项（公司、年份下拉框）
  - 在 VectorStore.search 方法中实现 Milvus 元数据过滤
  - 在查询界面中显示当前应用的过滤条件
  - _Requirements: 7.1, 7.2_

- [ ] 22. 实现查询历史功能
  - 在 store/query-store.ts 中使用 Zustand 创建查询历史状态管理
  - 在提交查询时保存查询和结果到 localStorage
  - 在 app/history/page.tsx 中创建历史记录页面
  - 展示历史查询列表（查询文本、时间、摘要）
  - 实现点击历史记录重新加载结果功能
  - 添加清空历史记录功能
  - _Requirements: 7.3, 7.4, 7.5_

- [ ] 23. 实现文档列表 API
  - 在 api/documents.py 中创建 GET /api/documents 端点
  - 支持分页参数（page, limit）
  - 支持过滤参数（company, year）
  - 从 Milvus 查询文档元数据（去重，按 doc_id 分组）
  - 返回文档列表和总数
  - _Requirements: 8.1_

- [ ] 24. 实现文档删除 API
  - 在 api/documents.py 中创建 DELETE /api/documents/{doc_id} 端点
  - 在 VectorStore 中实现 delete_by_doc_id 方法
  - 从 Milvus 中删除指定 doc_id 的所有向量
  - 返回删除结果
  - _Requirements: 8.2, 8.3_

- [ ] 25. 创建文档管理页面
  - 在 app/documents/page.tsx 中创建文档管理页面
  - 在 components/document-list.tsx 中创建文档列表组件
  - 展示文档列表（公司、年份、块数、操作按钮）
  - 实现分页和过滤功能
  - 添加删除按钮和确认对话框
  - 实现批量选择和批量删除功能
  - _Requirements: 8.1, 8.4_

- [ ]* 26. 添加日志记录
  - 在 utils/logger.py 中配置结构化日志（使用 loguru 或 structlog）
  - 在关键操作中添加日志记录（文档加载、查询、错误）
  - 记录文档管理操作日志
  - 配置日志级别和输出格式
  - _Requirements: 8.5_

## Phase 4: 优化和完善

- [ ]* 27. 性能优化
  - 实现文档向量化批处理优化（调整 batch_size）
  - 添加查询结果缓存（使用 functools.lru_cache 或 Redis）
  - 优化 Milvus 索引参数（根据数据规模调整）
  - 实现 Embedding 模型预加载和连接池
  - 添加 API 响应时间监控

- [ ]* 28. 错误处理完善
  - 完善所有 API 端点的错误处理
  - 实现统一的错误响应格式
  - 添加前端错误边界组件
  - 实现友好的错误提示信息
  - 添加错误日志记录

- [ ]* 29. 文档和部署
  - 完善 README.md（项目介绍、安装、使用说明）
  - 创建 API 文档（FastAPI 自动生成 + 补充说明）
  - 创建 docker-compose.yml 完整部署配置
  - 编写部署指南
  - 添加环境变量说明文档
