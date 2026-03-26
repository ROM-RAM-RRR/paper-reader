<template>
  <div class="home-view">
    <div class="main-content">
      <div class="search-section">
        <SearchBar @search="handleSearch" />
      </div>

      <div class="results-section">
        <!-- Loading state -->
        <div v-if="loading" class="loading-state">
          <el-skeleton :rows="5" animated />
          <p class="loading-text">正在检索论文并生成摘要...</p>
        </div>

        <!-- Error state -->
        <div v-else-if="error" class="error-state">
          <el-result
            icon="error"
            title="搜索失败"
            :sub-title="error"
          >
            <template #extra>
              <el-button type="primary" @click="retry">重试</el-button>
            </template>
          </el-result>
        </div>

        <!-- Results -->
        <div v-else-if="results.length" class="results-list">
          <div class="results-header">
            <span class="count">找到 {{ results.length }} 篇相关论文</span>
            <el-button link @click="exportResults">
              <el-icon><Download /></el-icon>
              导出结果
            </el-button>
          </div>

          <ResultCard
            v-for="paper in results"
            :key="paper.paper_id"
            :paper="paper"
          />
        </div>

        <!-- Empty state -->
        <div v-else class="empty-state">
          <el-result
            icon="info"
            title="开始搜索"
            sub-title="输入您感兴趣的研究主题，获取相关论文和AI生成的摘要"
          />
        </div>
      </div>
    </div>

    <aside class="sidebar">
      <HistorySidebar
        :history="history"
        @select="handleHistorySelect"
        @delete="handleHistoryDelete"
      />
    </aside>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { Download } from '@element-plus/icons-vue'
import SearchBar from '../components/SearchBar.vue'
import ResultCard from '../components/ResultCard.vue'
import HistorySidebar from '../components/HistorySidebar.vue'
import { searchAPI } from '../api'
import type { SearchRequest, Paper, HistoryItem } from '../api'

const results = ref<Paper[]>([])
const history = ref<HistoryItem[]>([])
const loading = ref(false)
const error = ref('')

// Fetch history on mount
const fetchHistory = async () => {
  try {
    const { data } = await searchAPI.getHistory()
    history.value = data.items
  } catch (e) {
    console.error('Failed to fetch history:', e)
  }
}

onMounted(fetchHistory)

const handleSearch = async (params: SearchRequest) => {
  loading.value = true
  error.value = ''

  try {
    const { data } = await searchAPI.search(params)
    results.value = data.results
    await fetchHistory() // Refresh history
  } catch (e: any) {
    error.value = e.response?.data?.detail || '搜索失败，请稍后重试'
  } finally {
    loading.value = false
  }
}

const handleHistorySelect = (item: HistoryItem) => {
  handleSearch({
    query: item.query,
    max_results: item.max_results,
    sort_by: item.sort_by,
    domains: item.domains
  })
}

const handleHistoryDelete = async (id: number) => {
  try {
    await searchAPI.deleteHistory(id)
    history.value = history.value.filter(h => h.id !== id)
    ElMessage.success('已删除')
  } catch (e) {
    ElMessage.error('删除失败')
  }
}

const retry = () => {
  error.value = ''
}

const exportResults = () => {
  const content = results.value.map(p => {
    return `标题: ${p.title}\n作者: ${p.authors.join(', ')}\n日期: ${p.date}\n摘要: ${p.abstract}\nAI摘要: ${p.summary}\n创新点: ${p.innovations?.join('; ')}\n链接: ${p.url}\n\n`
  }).join('---\n\n')

  const blob = new Blob([content], { type: 'text/plain;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `论文检索结果_${new Date().toISOString().slice(0, 10)}.txt`
  a.click()
  URL.revokeObjectURL(url)

  ElMessage.success('导出成功')
}
</script>

<style scoped>
.home-view {
  display: grid;
  grid-template-columns: 1fr 320px;
  gap: 24px;
  max-width: 1400px;
  margin: 0 auto;
  padding: 24px;
}

.main-content {
  min-width: 0;
}

.results-section {
  min-height: 400px;
}

.loading-state {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
}

.loading-text {
  text-align: center;
  color: #909399;
  margin-top: 16px;
}

.error-state {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
}

.results-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.results-header .count {
  font-size: 14px;
  color: #606266;
}

.empty-state {
  background: #fff;
  border-radius: 12px;
  padding: 24px;
}

.sidebar {
  position: sticky;
  top: 24px;
  align-self: start;
}

@media (max-width: 1024px) {
  .home-view {
    grid-template-columns: 1fr;
  }

  .sidebar {
    display: none;
  }
}
</style>