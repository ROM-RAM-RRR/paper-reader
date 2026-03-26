# PaperRAG - 智能论文检索与分析系统

一个基于Web的学术论文检索工具，能够从arXiv和Semantic Scholar检索相关论文，并使用AI生成论文摘要与创新点分析。

## 功能特性

- **多源检索**: 支持arXiv和Semantic Scholar学术数据库
- **AI摘要生成**: 使用Anthropic Claude API自动生成论文摘要和创新点
- **智能排序**: 按相关性、日期或引用次数排序
- **历史记录**: 保存搜索历史，方便回顾
- **结果导出**: 支持导出检索结果

## 技术栈

- 后端: FastAPI (Python 3.10+)
- 前端: Vue 3 + Element Plus + Vite
- AI: Anthropic Claude API

## 快速开始

### 1. 克隆项目

```bash
cd /mnt/e/AI_agent/paper_reader
```

### 2. 配置环境变量

```bash
cd backend
cp .env.example .env
# 编辑 .env，填入你的 Anthropic API Key
```

获取API Key: https://www.anthropic.com/

### 3. 安装依赖

```bash
# 后端依赖
cd backend
pip install -r requirements.txt

# 前端依赖
cd ../frontend
npm install
```

### 4. 启动服务

```bash
# 启动后端 (终端1)
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 8000

# 启动前端 (终端2)
cd frontend
npm run dev
```

### 5. 访问应用

打开浏览器访问: http://localhost:5173

## 项目结构

```
paper_reader/
├── backend/               # FastAPI后端
│   ├── app/
│   │   ├── api/          # API路由
│   │   ├── services/     # 业务逻辑
│   │   ├── models/       # 数据模型
│   │   └── db/           # 数据库
│   └── requirements.txt
├── frontend/             # Vue前端
│   ├── src/
│   │   ├── api/         # API客户端
│   │   ├── components/  # 组件
│   │   └── views/       # 页面视图
│   └── package.json
└── SPEC.md              # 技术规范
```

## 使用说明

1. 在搜索框输入研究主题或关键词
2. 调整返回数量、排序方式和学科领域
3. 点击"搜索论文"按钮
4. 等待检索和AI分析完成
5. 点击论文卡片查看摘要和创新点

## 注意事项

- AI摘要功能需要有效的Anthropic API Key
- 无API Key时系统仍可检索论文，但不会生成AI摘要
- 首次搜索可能需要较长时间（API调用）