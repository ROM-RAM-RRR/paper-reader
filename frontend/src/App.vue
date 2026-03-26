<template>
  <div id="app">
    <header class="app-header">
      <div class="header-content">
        <div class="logo">
          <el-icon :size="28"><Reading /></el-icon>
          <span class="title">PaperRAG</span>
        </div>
        <nav class="nav-links">
          <a href="#" class="active">论文检索</a>
          <a href="#">使用说明</a>
          <a href="#">关于</a>
        </nav>
      </div>
    </header>

    <main class="app-main">
      <Home />
    </main>

    <footer class="app-footer">
      <p>Powered by arXiv API & Semantic Scholar | AI summaries by Anthropic Claude</p>
    </footer>
  </div>
</template>

<script setup lang="ts">
import { Reading } from '@element-plus/icons-vue'
import Home from './views/Home.vue'
</script>

<style scoped>
.app-header {
  background: #fff;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  position: sticky;
  top: 0;
  z-index: 100;
}

.header-content {
  max-width: 1400px;
  margin: 0 auto;
  padding: 16px 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logo {
  display: flex;
  align-items: center;
  gap: 10px;
  color: #409eff;
}

.logo .title {
  font-size: 22px;
  font-weight: 700;
  color: #303133;
}

.nav-links {
  display: flex;
  gap: 24px;
}

.nav-links a {
  text-decoration: none;
  color: #606266;
  font-size: 14px;
  transition: color 0.2s;
}

.nav-links a:hover,
.nav-links a.active {
  color: #409eff;
}

.app-main {
  min-height: calc(100vh - 140px);
  padding: 24px 0;
}

.app-footer {
  text-align: center;
  padding: 20px;
  color: #909399;
  font-size: 13px;
  background: #f5f7fa;
}

.app-footer p {
  margin: 0;
}

@media (max-width: 768px) {
  .nav-links {
    display: none;
  }
}
</style>