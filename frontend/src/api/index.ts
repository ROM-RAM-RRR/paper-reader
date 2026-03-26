import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 60000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Response interceptor for error handling
api.interceptors.response.use(
  response => response,
  error => {
    console.error('API Error:', error)
    return Promise.reject(error)
  }
)

// Types
export interface SearchRequest {
  query: string
  max_results?: number
  sort_by?: string
  domains?: string[]
}

export interface Paper {
  paper_id: string
  title: string
  authors: string[]
  date?: string
  abstract: string
  url: string
  summary?: string
  innovations?: string[]
  citations?: number
  source?: string
  ai_generated?: boolean
}

export interface SearchResponse {
  results: Paper[]
  total: number
  query: string
  timestamp: string
}

export interface HistoryItem {
  id: number
  query: string
  max_results: number
  sort_by: string
  domains: string[]
  result_count: number
  timestamp: string
}

export interface HistoryResponse {
  items: HistoryItem[]
  total: number
}

// API functions
export const searchAPI = {
  search: (data: SearchRequest) => api.post<SearchResponse>('/search', data),
  getHistory: (skip = 0, limit = 20) => api.get<HistoryResponse>('/history', { params: { skip, limit } }),
  deleteHistory: (id: number) => api.delete(`/history/${id}`),
  getPaper: (paperId: string) => api.get(`/paper/${paperId}`)
}

export default api