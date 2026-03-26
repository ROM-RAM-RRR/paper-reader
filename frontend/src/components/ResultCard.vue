<template>
  <div class="result-card" @click="toggleExpand">
    <div class="card-header">
      <div class="source-badge" :class="paper.source?.toLowerCase()">
        {{ paper.source || 'arXiv' }}
      </div>
      <h3 class="title">{{ paper.title }}</h3>
    </div>

    <div class="meta-info">
      <span v-if="paper.authors?.length" class="authors">
        <el-icon><User /></el-icon>
        {{ paper.authors.slice(0, 3).join(', ') }}
        <span v-if="paper.authors.length > 3"> +{{ paper.authors.length - 3 }} more</span>
      </span>
      <span v-if="paper.date" class="date">
        <el-icon><Calendar /></el-icon>
        {{ paper.date }}
      </span>
      <span v-if="paper.citations" class="citations">
        <el-icon><Link /></el-icon>
        {{ paper.citations }} citations
      </span>
    </div>

    <div class="abstract" v-if="paper.abstract">
      <span class="label">摘要:</span>
      {{ truncatedAbstract }}
    </div>

    <!-- Expanded content -->
    <el-collapse-transition>
      <div v-show="expanded" class="expanded-content">
        <!-- AI Summary -->
        <div v-if="paper.summary" class="summary-section">
          <div class="section-header">
            <span class="label">AI生成的摘要</span>
            <el-tag v-if="paper.ai_generated" type="success" size="small">已完成</el-tag>
          </div>
          <p class="summary-text">{{ paper.summary }}</p>
        </div>

        <!-- Innovations -->
        <div v-if="paper.innovations?.length" class="innovations-section">
          <span class="label">创新点:</span>
          <ul class="innovations-list">
            <li v-for="(item, index) in paper.innovations" :key="index">
              {{ item }}
            </li>
          </ul>
        </div>

        <!-- Actions -->
        <div class="card-actions">
          <el-button type="primary" link :href="paper.url" target="_blank">
            <el-icon><Link /></el-icon>
            查看原文
          </el-button>
        </div>
      </div>
    </el-collapse-transition>

    <div class="expand-hint">
      <el-icon :class="{ rotated: expanded }">
        <ArrowDown />
      </el-icon>
      {{ expanded ? '收起详情' : '展开详情' }}
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { User, Calendar, Link, ArrowDown } from '@element-plus/icons-vue'
import type { Paper } from '../api'

const props = defineProps<{
  paper: Paper
}>()

const expanded = ref(false)

const truncatedAbstract = computed(() => {
  const abstract = props.paper.abstract || ''
  return abstract.length > 200 ? abstract.slice(0, 200) + '...' : abstract
})

const toggleExpand = () => {
  expanded.value = !expanded.value
}
</script>

<style scoped>
.result-card {
  background: #fff;
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 16px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
  cursor: pointer;
  transition: all 0.3s ease;
}

.result-card:hover {
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}

.card-header {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  margin-bottom: 12px;
}

.source-badge {
  padding: 4px 10px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 600;
  flex-shrink: 0;
}

.source-badge.arxiv {
  background: #e3f2fd;
  color: #1976d2;
}

.source-badge.semantic {
  background: #f3e5f5;
  color: #7b1fa2;
}

.title {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
  line-height: 1.5;
  margin: 0;
}

.meta-info {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
  margin-bottom: 12px;
  font-size: 13px;
  color: #909399;
}

.meta-info span {
  display: flex;
  align-items: center;
  gap: 4px;
}

.abstract {
  font-size: 14px;
  color: #606266;
  line-height: 1.6;
  margin-bottom: 8px;
}

.label {
  font-weight: 600;
  color: #303133;
}

.expanded-content {
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid #ebeef5;
}

.summary-section {
  margin-bottom: 16px;
}

.section-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 8px;
}

.summary-text {
  font-size: 14px;
  color: #606266;
  line-height: 1.8;
  padding: 12px;
  background: #f5f7fa;
  border-radius: 8px;
}

.innovations-section {
  margin-bottom: 16px;
}

.innovations-list {
  margin: 8px 0 0 0;
  padding-left: 20px;
}

.innovations-list li {
  font-size: 14px;
  color: #606266;
  line-height: 1.6;
  margin-bottom: 6px;
}

.card-actions {
  display: flex;
  gap: 12px;
}

.expand-hint {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 4px;
  margin-top: 12px;
  font-size: 13px;
  color: #909399;
}

.expand-hint .el-icon {
  transition: transform 0.3s ease;
}

.expand-hint .el-icon.rotated {
  transform: rotate(180deg);
}
</style>