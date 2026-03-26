# 论文检索与分析系统 - 技术规范

## 1. 项目概述

**项目名称**: PaperRAG - 智能论文检索与分析系统
**项目类型**: Web应用（前后端分离）
**核心功能**: 用户输入主题和限定条件，系统从在线学术数据库检索相关论文，并生成每篇论文的主要内容摘要与创新点分析
**目标用户**: 科研人员、学生、学术研究者

## 2. 技术栈

### 后端
- **框架**: FastAPI (Python 3.10+)
- **数据库**: SQLite (轻量级存储)
- **HTTP客户端**: httpx
- **AI处理**: Anthropic Claude API (用于生成摘要和创新点)

### 前端
- **框架**: Vue 3 + TypeScript
- **UI库**: Element Plus
- **构建工具**: Vite
- **HTTP客户端**: Axios

### 外部API
- **arXiv API**: 检索计算机科学、物理等领域的预印本论文
- **Semantic Scholar API**: 检索学术论文的元数据、摘要和引用信息
- **Anthropic Claude API**: 生成论文摘要和创新点分析

## 3. 功能模块

### 3.1 论文检索模块
- 支持按关键词、作者、日期范围检索
- 支持按学科领域过滤（cs, physics, bio, etc.）
- 支持设置返回结果数量限制（默认10篇）
- 去重和排序（按相关性/日期/引用数）

### 3.2 摘要生成模块
- 提取论文基本信息（标题、作者、日期、期刊/会议）
- 生成论文主要内容摘要（300-500字）
- 提取并分析论文创新点（2-4条）
- 列出论文的关键引用

### 3.3 历史记录模块
- 保存用户的检索历史
- 支持查看历史结果
- 支持删除历史记录

## 4. API设计

### 后端API端点

```
POST /api/search - 论文检索
GET  /api/history - 获取检索历史
DELETE /api/history/{id} - 删除历史记录
GET  /api/paper/{paper_id} - 获取论文详情
```

### 请求/响应格式

**POST /api/search**
```json
// Request
{
  "query": "transformer attention mechanism",
  "max_results": 10,
  "sort_by": "relevance",  // relevance, date, citations
  "domains": ["cs"]  // cs, physics, bio, etc.
}

// Response
{
  "results": [
    {
      "paper_id": "arxiv:2303.08774",
      "title": "GPT-4 Technical Report",
      "authors": ["OpenAI"],
      "date": "2023-03-15",
      "abstract": "...",
      "summary": "...",  // AI生成的摘要
      "innovations": ["...", "..."],  // AI识别的创新点
      "url": "https://arxiv.org/abs/2303.08774",
      "citations": 5200
    }
  ],
  "total": 10
}
```

## 5. 前端页面设计

### 5.1 首页/搜索页面
- 搜索输入框（支持高级筛选）
- 搜索按钮
- 历史记录列表（侧边栏）
- 检索结果展示区

### 5.2 结果展示
- 论文卡片列表
- 每个卡片包含：标题、作者、日期、摘要、AI分析结果
- 展开查看详情
- 导出/分享功能

### 5.3 响应式布局
- 桌面端：左侧历史记录，右侧搜索+结果
- 移动端：顶部搜索，下方结果列表

## 6. 项目结构

```
paper_reader/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py          # FastAPI应用入口
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   └── routes.py    # API路由
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── search.py    # 检索服务
│   │   │   └── summary.py   # 摘要生成服务
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── schemas.py   # Pydantic模型
│   │   └── db/
│   │       ├── __init__.py
│   │       └── database.py  # SQLite数据库
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── main.ts
│   │   ├── App.vue
│   │   ├── api/
│   │   │   └── index.ts
│   │   ├── components/
│   │   │   ├── SearchBar.vue
│   │   │   ├── ResultCard.vue
│   │   │   └── HistorySidebar.vue
│   │   ├── views/
│   │   │   ├── Home.vue
│   │   │   └── Result.vue
│   │   └── style.css
│   ├── index.html
│   ├── package.json
│   ├── vite.config.ts
│   └── tsconfig.json
└── README.md
```

## 7. 验收标准

1. 用户输入搜索主题后，系统能在5秒内返回初步结果
2. 每篇论文都能生成可读的摘要和创新点
3. Web界面美观、响应流畅
4. 历史记录功能正常
5. 错误处理完善，用户体验良好

## 8. 扩展性考虑

- 支持更多学术数据库（PubMed, ICLR, NeurIPS等）
- 支持自定义摘要模板
- 支持用户登录和数据同步
- 支持论文PDF下载和阅读