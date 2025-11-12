export interface Article {
  id: string
  title: string
  content?: string
  summary?: string
  url: string
  image_url?: string
  source_name?: string
  author?: string
  published_at?: string
  category?: string
  sentiment_label?: string
  view_count: number
  is_saved?: boolean
}

export interface ArticleListResponse {
  articles: Article[]
  total: number
  page: number
  page_size: number
  total_pages: number
}

export interface User {
  id: string
  email: string
  username?: string
  full_name?: string
}

export interface Category {
  id: string
  name: string
  slug: string
}

