# Contributing to FinSight

感谢你对 FinSight 项目的关注！我们欢迎所有形式的贡献。

## 如何贡献

### 报告 Bug

如果你发现了 bug，请创建一个 Issue 并包含以下信息：

- Bug 的详细描述
- 复现步骤
- 预期行为
- 实际行为
- 环境信息（操作系统、Python 版本、Node.js 版本等）
- 相关的日志或截图

### 提出新功能

如果你有新功能的想法：

1. 先检查 Issues 中是否已有类似建议
2. 创建一个新的 Issue，描述你的想法
3. 等待维护者的反馈
4. 如果获得批准，可以开始实现

### 提交代码

1. **Fork 项目**
   ```bash
   # 在 GitHub 上 Fork 项目
   # 然后 clone 到本地
   git clone https://github.com/your-username/FinSight.git
   cd FinSight
   ```

2. **创建分支**
   ```bash
   git checkout -b feature/your-feature-name
   # 或
   git checkout -b fix/your-bug-fix
   ```

3. **设置开发环境**
   
   后端：
   ```bash
   cd backend
   uv sync
   cp .env.example .env
   # 编辑 .env 添加必要的配置
   ```
   
   前端：
   ```bash
   cd frontend
   npm install
   cp .env.local.example .env.local
   ```

4. **进行修改**
   - 遵循项目的代码风格
   - 添加必要的测试
   - 更新相关文档

5. **测试你的修改**
   
   后端：
   ```bash
   cd backend
   uv run pytest
   ```
   
   前端：
   ```bash
   cd frontend
   npm run lint
   npm run build
   ```

6. **提交代码**
   ```bash
   git add .
   git commit -m "feat: add your feature description"
   # 或
   git commit -m "fix: fix your bug description"
   ```
   
   提交信息格式：
   - `feat:` 新功能
   - `fix:` Bug 修复
   - `docs:` 文档更新
   - `style:` 代码格式调整
   - `refactor:` 代码重构
   - `test:` 测试相关
   - `chore:` 构建或辅助工具的变动

7. **推送到 GitHub**
   ```bash
   git push origin feature/your-feature-name
   ```

8. **创建 Pull Request**
   - 在 GitHub 上创建 Pull Request
   - 填写 PR 模板
   - 等待代码审查

## 代码规范

### Python (后端)

- 遵循 PEP 8 规范
- 使用类型注解
- 函数和类添加 docstring
- 使用 `black` 格式化代码
- 使用 `ruff` 进行 linting

### TypeScript (前端)

- 遵循 ESLint 配置
- 使用 TypeScript 严格模式
- 组件使用函数式组件
- 使用 Prettier 格式化代码

## 项目结构

```
FinSight/
├── backend/              # Python FastAPI 后端
│   ├── src/finsight/
│   │   ├── api/         # API 路由
│   │   ├── services/    # 业务逻辑
│   │   ├── models/      # 数据模型
│   │   ├── schemas/     # Pydantic schemas
│   │   └── utils/       # 工具函数
│   └── tests/           # 测试
├── frontend/            # Next.js 前端
│   ├── app/            # Next.js App Router
│   ├── components/     # React 组件
│   └── lib/            # 工具库
└── .kiro/              # 开发规范
```

## 开发流程

1. 查看 `.kiro/specs/financial-rag-system/` 中的需求和设计文档
2. 选择一个任务或创建新的 Issue
3. 在本地开发和测试
4. 提交 Pull Request
5. 等待代码审查和合并

## 社区准则

- 尊重所有贡献者
- 保持友好和专业的沟通
- 接受建设性的反馈
- 帮助新手贡献者

## 问题和讨论

- 使用 GitHub Issues 报告 bug 和提出功能请求
- 使用 GitHub Discussions 进行一般性讨论
- 加入我们的社区频道（如果有）

## License

通过贡献代码，你同意你的贡献将在 MIT License 下发布。

感谢你的贡献！🎉
