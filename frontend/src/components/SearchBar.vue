<template>
  <div class="search-bar">
    <el-form :model="form" @submit.prevent="handleSearch">
      <div class="search-input-wrapper">
        <el-input
          v-model="form.query"
          placeholder="输入论文主题、关键词或研究领域..."
          size="large"
          class="search-input"
          @keyup.enter="handleSearch"
        >
          <template #prefix>
            <el-icon><Search /></el-icon>
          </template>
        </el-input>
        <el-button type="primary" size="large" @click="handleSearch" :loading="loading">
          搜索论文
        </el-button>
      </div>

      <div class="search-options">
        <div class="option-group">
          <span class="label">返回数量:</span>
          <el-select v-model="form.max_results" size="small">
            <el-option :value="5" label="5篇" />
            <el-option :value="10" label="10篇" />
            <el-option :value="20" label="20篇" />
            <el-option :value="30" label="30篇" />
          </el-select>
        </div>

        <div class="option-group">
          <span class="label">排序方式:</span>
          <el-select v-model="form.sort_by" size="small">
            <el-option value="relevance" label="相关性" />
            <el-option value="date" label="最新发布" />
            <el-option value="citations" label="引用次数" />
          </el-select>
        </div>

        <div class="option-group">
          <span class="label">学科领域:</span>
          <el-checkbox-group v-model="form.domains" size="small">
            <el-checkbox label="cs" value="cs">计算机科学</el-checkbox>
            <el-checkbox label="physics" value="physics">物理学</el-checkbox>
            <el-checkbox label="bio" value="bio">生物学</el-checkbox>
            <el-checkbox label="math" value="math">数学</el-checkbox>
          </el-checkbox-group>
        </div>
      </div>
    </el-form>
  </div>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import { Search } from '@element-plus/icons-vue'
import type { SearchRequest } from '../api'

const emit = defineEmits<{
  search: [data: SearchRequest]
}>()

const loading = ref(false)

const form = reactive<SearchRequest>({
  query: '',
  max_results: 10,
  sort_by: 'relevance',
  domains: ['cs']
})

const handleSearch = async () => {
  if (!form.query.trim()) {
    return
  }

  loading.value = true
  try {
    emit('search', { ...form })
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.search-bar {
  background: #fff;
  padding: 24px;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
  margin-bottom: 24px;
}

.search-input-wrapper {
  display: flex;
  gap: 12px;
  margin-bottom: 16px;
}

.search-input {
  flex: 1;
}

.search-input :deep(.el-input__wrapper) {
  border-radius: 8px;
}

.search-options {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  align-items: center;
}

.option-group {
  display: flex;
  align-items: center;
  gap: 8px;
}

.label {
  font-size: 14px;
  color: #606266;
}

@media (max-width: 768px) {
  .search-options {
    flex-direction: column;
    align-items: flex-start;
  }
}
</style>