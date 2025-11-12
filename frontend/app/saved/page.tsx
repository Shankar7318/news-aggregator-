'use client'

import { useQuery } from '@tanstack/react-query'
import Header from '@/components/Header'
import ArticleCard from '@/components/ArticleCard'
import LoadingSpinner from '@/components/LoadingSpinner'
import { getSavedArticles } from '@/lib/api'
import { useAuth } from '@/contexts/AuthContext'
import { useRouter } from 'next/navigation'
import { useEffect } from 'react'

export default function SavedPage() {
  const { user } = useAuth()
  const router = useRouter()

  useEffect(() => {
    if (!user) {
      router.push('/login')
    }
  }, [user, router])

  const { data: articles, isLoading } = useQuery({
    queryKey: ['saved-articles'],
    queryFn: getSavedArticles,
    enabled: !!user,
  })

  if (!user) {
    return null
  }

  return (
    <div className="min-h-screen bg-white dark:bg-gray-900">
      <Header />
      
      <main className="container mx-auto px-4 py-8 max-w-7xl">
        <h1 className="text-3xl font-bold text-gray-900 dark:text-white mb-8">
          Saved Articles
        </h1>

        {isLoading ? (
          <div className="flex justify-center items-center py-20">
            <LoadingSpinner />
          </div>
        ) : articles && articles.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {articles.map((article: any) => (
              <ArticleCard
                key={article.article_id}
                article={{
                  id: article.article_id,
                  title: article.title,
                  summary: article.summary,
                  url: article.url,
                  image_url: article.image_url,
                  source_name: article.source_name,
                  published_at: article.saved_at,
                  view_count: 0,
                  is_saved: true,
                }}
              />
            ))}
          </div>
        ) : (
          <div className="text-center py-20">
            <p className="text-gray-500 dark:text-gray-400">
              No saved articles yet. Start saving articles to see them here!
            </p>
          </div>
        )}
      </main>
    </div>
  )
}

