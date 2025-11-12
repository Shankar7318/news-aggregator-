import axios from 'axios'
import type { Article, ArticleListResponse, User } from '@/types'

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// Handle token refresh on 401
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token')
      localStorage.removeItem('refresh_token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export const fetchArticles = async (
  page: number = 1,
  pageSize: number = 20,
  category?: string,
  search?: string
): Promise<ArticleListResponse> => {
  const params = new URLSearchParams({
    page: page.toString(),
    page_size: pageSize.toString(),
  })
  
  if (category) params.append('category', category)
  if (search) params.append('search', search)
  
  const response = await api.get(`/api/v1/news?${params.toString()}`)
  return response.data
}

export const fetchArticle = async (id: string): Promise<Article> => {
  const response = await api.get(`/api/v1/news/${id}`)
  return response.data
}

export const fetchCategories = async () => {
  const response = await api.get('/api/v1/news/categories/list')
  return response.data
}

export const login = async (email: string, password: string) => {
  const formData = new URLSearchParams()
  formData.append('username', email)
  formData.append('password', password)
  
  const response = await api.post('/api/v1/auth/login', formData, {
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded',
    },
  })
  
  if (response.data.access_token) {
    localStorage.setItem('access_token', response.data.access_token)
    localStorage.setItem('refresh_token', response.data.refresh_token)
  }
  
  return response.data
}

export const register = async (data: {
  email: string
  password: string
  username?: string
  full_name?: string
}) => {
  const response = await api.post('/api/v1/auth/register', data)
  return response.data
}

export const getCurrentUser = async (): Promise<User> => {
  const response = await api.get('/api/v1/auth/me')
  return response.data
}

export const saveArticle = async (articleId: string) => {
  const response = await api.post(`/api/v1/users/saved/${articleId}`)
  return response.data
}

export const unsaveArticle = async (articleId: string) => {
  const response = await api.delete(`/api/v1/users/saved/${articleId}`)
  return response.data
}

export const getSavedArticles = async () => {
  const response = await api.get('/api/v1/users/saved')
  return response.data
}

export const fetchNews = async () => {
  const response = await api.post('/api/v1/news/fetch')
  return response.data
}

