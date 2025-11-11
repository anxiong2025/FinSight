# Design Document

## Overview

本系统是一个金融领域的 RAG（Retrieval-Augmented Generation）学习项目，采用前后端分离架构。后端使用 FastAPI 提供 RESTful API，前端使用 Next.js 构建现代化 Web 界面。核心流程包括：文档加载 → 文本分块 → 向量化 → Milvus 存储 → 语义检索 → LLM 生成回答。

### 技术栈

**后端：**
- Python 3.11+
- FastAPI（Web 框架）
- UV（包管理）
- Hugging Face Datasets（数据加载）
- Sentence Transformers / OpenAI Embeddings（向量化）
- Pymilvus（Milvus 客户端）
- LangChain（可选，用于 LLM 编排）
- OpenAI API / 本地 LLM（文本生成）

**前端：**
- TypeScript
- Next.js 14+ (App Router)
- Tailwind CSS
- shadcn/ui
- React Query（数据获取）
- Zustand（状态管理）

**基础设施：**
- Milvus（向量数据库）
- Docker（容器化部署）

## Architecture

### 系统架构图

```mermaid
graph TB
    subgraph "Frontend - Next.js"
        UI[UI Components]
        Pages[Pages/Routes]
        API_Client[API Client]
    end
    
    subgraph "Backend - FastAPI"
        API[API Layer]
        Services[Service Layer]
        Models[Data Models]
    end
    
    subgraph "Core Services"
        DocProcessor[Document Processor]
        EmbedService[Embedding Service]
        QueryEngine[Query Engine]
        LLMService[LLM Service]
    end
    
    subgraph "External Services"
        HF[Hugging Face Datasets]
        Milvus[(Milvus Vector DB)]
        LLM_API[LLM API]
    end
    
    UI --> Pages
    Pages --> API_Client
    API_Client -->|HTTP/REST| API
    
    API --> Services
    Services --> DocProcessor
    Services --> QueryEngine
    
    DocProcessor --> EmbedService
    DocProcessor --> Milvus
    
    QueryEngine --> EmbedService
    QueryEngine --> Milvus
    QueryEngine --> LLMService
    
    LLMService --> LLM_API
    DocProcessor --> HF
    
    EmbedService --> Milvus
```

### 后端目录结构

```
backend/
├── pyproject.toml              # UV 项目配置
├── uv.lock                     # 依赖锁定文件
├── .python-version             # Python 版本
├── src/
│   └── financial_rag/
│       ├── __init__.py
│       ├── main.py             # FastAPI 应用入口
│       ├── config.py           # 配置管理
│       ├── api/                # API 路由层
│       │   ├── __init__.py
│       │   ├── health.py       # 健康检查
│       │   ├── documents.py    # 文档管理 API
│       │   ├── query.py        # 查询 API
│       │   └── stats.py        # 统计 API
│       ├── services/           # 业务逻辑层
│       │   ├── __init__.py
│       │   ├── document_processor.py
│       │   ├── embedding_service.py
│       │   ├── vector_store.py
│       │   ├── query_engine.py
│       │   └── llm_service.py
│       ├── models/             # 数据模型
│       │   ├── __init__.py
│       │   ├── document.py
│       │   ├── query.py
│       │   └── response.py
│       ├── utils/              # 工具函数
│       │   ├── __init__.py
│       │   ├── logger.py
│       │   └── text_utils.py
│       └── schemas/            # Pydantic schemas
│           ├── __init__.py
│           ├── document.py
│           ├── query.py
│           └── response.py
├── tests/                      # 测试
└── scripts/                    # 脚本工具
    └── init_db.py              # 初始化数据库
```

### 前端目录结构

```
frontend/
├── package.json
├── tsconfig.json
├── tailwind.config.ts
├── next.config.js
├── src/
│   ├── app/                    # Next.js App Router
│   │   ├── layout.tsx          # 根布局
│   │   ├── page.tsx            # 首页（查询界面）
│   │   ├── loading/            # 数据加载状态页
│   │   ├── stats/              # 统计页面
│   │   ├── history/            # 查询历史页
│   │   └── documents/          # 文档管理页
│   ├── components/             # React 组件
│   │   ├── ui/                 # shadcn/ui 组件
│   │   ├── query-form.tsx
│   │   ├── result-display.tsx
│   │   ├── document-list.tsx
│   │   └── stats-card.tsx
│   ├── lib/                    # 工具库
│   │   ├── api-client.ts       # API 客户端
│   │   ├── utils.ts
│   │   └── types.ts
│   ├── hooks/                  # 自定义 Hooks
│   │   ├── use-query.ts
│   │   └── use-stats.ts
│   └── store/                  # 状态管理
│       └── query-store.ts
└── public/
```

## Components and Interfaces

### 1. Document Processor

**职责：** 从 Hugging Face 加载数据集，解析文档，分块处理

**核心方法：**
```python
class DocumentProcessor:
    def load_dataset(self, dataset_name: str, split: str = "train") -> Dataset
    def parse_document(self, doc: dict) -> Document
    def chunk_text(self, text: str, chunk_size: int = 512, overlap: int = 50) -> List[TextChunk]
    def process_batch(self, documents: List[dict]) -> List[DocumentChunk]
```

**配置参数：**
- `chunk_size`: 文本块大小（默认 512 tokens）
- `overlap`: 块之间重叠大小（默认 50 tokens）
- `max_documents`: 最大处理文档数（用于测试）

### 2. Embedding Service

**职责：** 将文本转换为向量表示

**核心方法：**
```python
class EmbeddingService:
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2")
    def embed_text(self, text: str) -> List[float]
    def embed_batch(self, texts: List[str]) -> List[List[float]]
    def get_embedding_dimension(self) -> int
```

**模型选择：**
- **开发/测试**: `sentence-transformers/all-MiniLM-L6-v2` (384 维，快速)
- **生产**: `text-embedding-ada-002` (OpenAI) 或 `bge-large-en-v1.5` (1024 维，高质量)

### 3. Vector Store (Milvus)

**职责：** 管理 Milvus 连接，存储和检索向量

**核心方法：**
```python
class VectorStore:
    def __init__(self, host: str, port: int, collection_name: str)
    def create_collection(self, dimension: int, index_type: str = "IVF_FLAT")
    def insert_vectors(self, vectors: List[List[float]], metadata: List[dict]) -> List[str]
    def search(self, query_vector: List[float], top_k: int = 5, filters: dict = None) -> List[SearchResult]
    def delete_by_ids(self, ids: List[str]) -> bool
    def get_collection_stats(self) -> dict
```

**Collection Schema:**
```python
{
    "id": "VARCHAR(64)",           # 主键
    "vector": "FLOAT_VECTOR(384)", # 向量字段
    "text": "VARCHAR(65535)",      # 原始文本
    "doc_id": "VARCHAR(64)",       # 文档 ID
    "company": "VARCHAR(256)",     # 公司名称
    "year": "INT64",               # 年份
    "chunk_index": "INT64",        # 块索引
    "metadata": "JSON"             # 其他元数据
}
```

**索引配置：**
- 索引类型: IVF_FLAT (开发) / HNSW (生产)
- 相似度度量: L2 或 IP (内积)
- nlist: 1024 (IVF 参数)

### 4. Query Engine

**职责：** 处理用户查询，协调检索和生成流程

**核心方法：**
```python
class QueryEngine:
    def __init__(self, embedding_service: EmbeddingService, 
                 vector_store: VectorStore, 
                 llm_service: LLMService)
    
    def search(self, query: str, top_k: int = 5, filters: dict = None) -> SearchResponse
    def query_with_llm(self, query: str, top_k: int = 5, filters: dict = None) -> QueryResponse
    def _build_context(self, search_results: List[SearchResult]) -> str
    def _build_prompt(self, query: str, context: str) -> str
```

**查询流程：**
1. 将用户查询转换为向量
2. 在 Milvus 中执行向量检索
3. 获取 Top-K 相关文档块
4. 构建包含上下文的提示词
5. 调用 LLM 生成回答
6. 返回回答和引用来源

### 5. LLM Service

**职责：** 调用 LLM API 生成回答

**核心方法：**
```python
class LLMService:
    def __init__(self, provider: str = "openai", model: str = "gpt-3.5-turbo")
    def generate(self, prompt: str, max_tokens: int = 500, temperature: float = 0.7) -> str
    def generate_stream(self, prompt: str) -> Iterator[str]
```

**Prompt 模板：**
```python
PROMPT_TEMPLATE = """
You are a financial analyst assistant. Answer the question based on the provided context from SEC 10-K filings.

Context:
{context}

Question: {question}

Instructions:
- Provide a clear and concise answer based on the context
- Cite specific information from the context when possible
- If the context doesn't contain enough information, say so
- Use professional financial terminology

Answer:
"""
```

### 6. API Endpoints

**健康检查：**
```
GET /health
Response: {"status": "ok", "version": "0.1.0"}
```

**文档管理：**
```
POST /api/documents/load
Body: {"dataset": "sec-api/sec-10k", "max_docs": 100}
Response: {"task_id": "...", "status": "processing"}

GET /api/documents/load/{task_id}
Response: {"status": "completed", "processed": 100, "indexed": 500}

GET /api/documents
Query: ?page=1&limit=20&company=Apple
Response: {"documents": [...], "total": 100}

DELETE /api/documents/{doc_id}
Response: {"success": true}
```

**查询：**
```
POST /api/query
Body: {
  "query": "What was Apple's revenue in 2022?",
  "top_k": 5,
  "filters": {"company": "Apple Inc.", "year": 2022},
  "use_llm": true
}
Response: {
  "answer": "According to the 10-K filing...",
  "sources": [
    {"text": "...", "score": 0.95, "metadata": {...}},
    ...
  ],
  "query_time_ms": 234
}
```

**统计：**
```
GET /api/stats
Response: {
  "total_documents": 100,
  "total_chunks": 5000,
  "vector_dimension": 384,
  "index_size_mb": 45.2
}
```

## Data Models

### Document

```python
@dataclass
class Document:
    id: str
    company: str
    year: int
    filing_type: str  # "10-K"
    text: str
    metadata: dict
    created_at: datetime
```

### DocumentChunk

```python
@dataclass
class DocumentChunk:
    id: str
    doc_id: str
    text: str
    chunk_index: int
    vector: Optional[List[float]]
    metadata: dict
```

### QueryRequest

```python
class QueryRequest(BaseModel):
    query: str
    top_k: int = 5
    filters: Optional[dict] = None
    use_llm: bool = True
```

### QueryResponse

```python
class QueryResponse(BaseModel):
    answer: Optional[str]
    sources: List[SearchResult]
    query_time_ms: float
    model_used: Optional[str]
```

### SearchResult

```python
class SearchResult(BaseModel):
    id: str
    text: str
    score: float
    metadata: dict
```

## Error Handling

### 错误类型

```python
class RAGException(Exception):
    """基础异常类"""
    pass

class DocumentProcessingError(RAGException):
    """文档处理错误"""
    pass

class EmbeddingError(RAGException):
    """向量化错误"""
    pass

class VectorStoreError(RAGException):
    """向量数据库错误"""
    pass

class LLMError(RAGException):
    """LLM 调用错误"""
    pass
```

### API 错误响应

```python
class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str]
    code: str

# HTTP 状态码映射
# 400: 请求参数错误
# 404: 资源不存在
# 500: 服务器内部错误
# 503: 外部服务不可用（Milvus, LLM API）
```

### 降级策略

1. **LLM 不可用**: 返回检索结果，不生成回答
2. **Milvus 连接失败**: 返回 503，提示稍后重试
3. **Embedding 失败**: 记录错误，跳过该文档块
4. **数据加载超时**: 支持断点续传

## Testing Strategy

### 单元测试

**覆盖范围：**
- Document Processor: 文本分块逻辑
- Embedding Service: 向量生成和批处理
- Vector Store: CRUD 操作
- Query Engine: 提示词构建和结果处理
- LLM Service: API 调用和错误处理

**工具：**
- pytest
- pytest-asyncio
- pytest-mock

### 集成测试

**测试场景：**
1. 端到端文档加载流程
2. 查询 → 检索 → 生成完整流程
3. Milvus 连接和数据持久化
4. API 端点响应验证

### 前端测试

**工具：**
- Vitest (单元测试)
- React Testing Library (组件测试)

**覆盖范围：**
- API Client 调用逻辑
- 核心组件渲染
- 用户交互流程

## Configuration Management

### 环境变量

```bash
# Backend (.env)
MILVUS_HOST=localhost
MILVUS_PORT=19530
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...
CHUNK_SIZE=512
CHUNK_OVERLAP=50
LOG_LEVEL=INFO

# Frontend (.env.local)
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 配置文件

```python
# config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Milvus
    milvus_host: str = "localhost"
    milvus_port: int = 19530
    collection_name: str = "sec_10k_chunks"
    
    # Embedding
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    embedding_dimension: int = 384
    
    # LLM
    llm_provider: str = "openai"
    llm_model: str = "gpt-3.5-turbo"
    openai_api_key: str
    
    # Document Processing
    chunk_size: int = 512
    chunk_overlap: int = 50
    max_chunk_length: int = 1000
    
    # API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    cors_origins: list = ["http://localhost:3000"]
    
    class Config:
        env_file = ".env"

settings = Settings()
```

## Performance Considerations

### 优化策略

1. **批量处理**: 文档向量化和插入使用批处理（batch_size=100）
2. **异步处理**: 文档加载使用后台任务（FastAPI BackgroundTasks）
3. **连接池**: Milvus 连接复用
4. **缓存**: 
   - 查询结果缓存（Redis，可选）
   - Embedding 模型加载缓存
5. **索引优化**: 根据数据规模选择合适的索引类型

### 性能指标

- 文档处理速度: ~100 docs/min
- 向量检索延迟: <100ms (P95)
- 端到端查询延迟: <2s (包含 LLM)
- 并发支持: 10+ 并发查询

## Security Considerations

1. **API 密钥管理**: 使用环境变量，不提交到代码库
2. **输入验证**: 所有 API 输入使用 Pydantic 验证
3. **CORS 配置**: 限制允许的前端域名
4. **Rate Limiting**: API 限流（可选，使用 slowapi）
5. **日志脱敏**: 不记录敏感信息

## Deployment

### 开发环境

```bash
# 后端
cd backend
uv sync
uv run uvicorn financial_rag.main:app --reload

# 前端
cd frontend
npm install
npm run dev

# Milvus (Docker)
docker-compose up -d milvus
```

### 生产环境（简化）

```bash
# Docker Compose
docker-compose up -d

# 包含服务：
# - FastAPI backend
# - Next.js frontend (静态导出或 Node 服务)
# - Milvus standalone
```

## Future Enhancements

1. **多模态支持**: 处理财报中的表格和图表
2. **增量更新**: 支持新文档的增量索引
3. **多租户**: 支持多用户隔离
4. **高级分析**: 财报对比、趋势分析
5. **性能监控**: 集成 Prometheus + Grafana
