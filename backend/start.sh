# 启动后端 (需要先设置 ANTHROPIC_API_KEY)
cd "$(dirname "$0")/backend"
source .env 2>/dev/null || true
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload