<template>
  <div class="history-sidebar">
    <div class="sidebar-header">
      <h3>
        <el-icon><Clock /></el-icon>
        搜索历史
      </h3>
      <el-button
        v-if="history.length"
        type="danger"
        link
        size="small"
        @click="clearAll"
      >
        清空
      </el-button>
    </div>

    <div class="history-list" v-if="history.length">
      <div
        v-for="item in history"
        :key="item.id"
        class="history-item"
        @click="$emit('select', item)"
      >
        <div class="item-query">{{ item.query }}</div>
        <div class="item-meta">
          <span>{{ item.result_count }} 篇结果</span>
          <span>{{ formatTime(item.timestamp) }}</span>
        </div>
        <el-button
          type="danger"
          link
          size="small"
          class="delete-btn"
          @click.stop="$emit('delete', item.id)"
        >
          <el-icon><Delete /></el-icon>
        </el-button>
      </div>
    </div>

    <div class="empty-state" v-else>
      <el-icon size="48"><Document /></el-icon>
      <p>暂无搜索历史</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { Clock, Delete, Document } from '@element-plus/icons-vue'
import type { HistoryItem } from '../api'

defineProps<{
  history: HistoryItem[]
}>()

defineEmits<{
  select: [item: HistoryItem]
  delete: [id: number]
}>()

const formatTime = (timestamp: string) => {
  const date = new Date(timestamp)
  const now = new Date()
  const diff = now.getTime() - date.getTime()

  const minutes = Math.floor(diff / 60000)
  const hours = Math.floor(diff / 3600000)
  const days = Math.floor(diff / 86400000)

  if (minutes < 1) return '刚刚'
  if (minutes < 60) return `${minutes}分钟前`
  if (hours < 24) return `${hours}小时前`
  if (days < 7) return `${days}天前`

  return date.toLocaleDateString('zh-CN')
}

const clearAll = () => {
  // Emit clear event
}
</script>

<style scoped>
.history-sidebar {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
}

.sidebar-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
  padding-bottom: 12px;
  border-bottom: 1px solid #ebeef5;
}

.sidebar-header h3 {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 16px;
  font-weight: 600;
  color: #303133;
  margin: 0;
}

.history-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.history-item {
  padding: 12px;
  border-radius: 8px;
  background: #f5f7fa;
  cursor: pointer;
  transition: all 0.2s ease;
  position: relative;
}

.history-item:hover {
  background: #ecf5ff;
}

.item-query {
  font-size: 14px;
  color: #303133;
  margin-bottom: 6px;
  padding-right: 24px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.item-meta {
  display: flex;
  justify-content: space-between;
  font-size: 12px;
  color: #909399;
}

.delete-btn {
  position: absolute;
  top: 8px;
  right: 8px;
  opacity: 0;
  transition: opacity 0.2s ease;
}

.history-item:hover .delete-btn {
  opacity: 1;
}

.empty-state {
  text-align: center;
  padding: 40px 20px;
  color: #909399;
}

.empty-state .el-icon {
  margin-bottom: 12px;
}

.empty-state p {
  margin: 0;
}
</style>