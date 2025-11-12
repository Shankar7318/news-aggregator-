'use client'

import { useParams, useRouter } from 'next/navigation'
import { useQuery } from '@tanstack/react-query'
import Header from '@/components/Header'
import LoadingSpinner from '@/components/LoadingSpinner'
import { fetchArticle } from '@/lib/api'
import { format } from 'date-fns'
import { Bookmark, ExternalLink, ArrowLeft } from 'lucide-react'
import { useAuth } from '@/contexts/AuthContext'
import { useState } from 'react'

export default function ArticlePage() {
  const params = useParams()
  const router = useRouter()
  const { user, saveArticle, unsaveArticle } = useAuth()
  const [isSaving, setIsSaving] = useState(false)
  
  const { data: article, isLoading, error } = useQuery({
    queryKey: ['article', params.id],
    queryFn: () => fetchArticle(params.id as string),
  })

  const handleSave = async () => {
    if (!user || !article) return
    
    setIsSaving(true)
    try {
      if (article.is_saved) {
        await unsaveArticle(article.id)
      } else {
        await saveArticle(article.id)
      }
    } catch (error) {
      console.error('Error saving article:', error)
    } finally {
      setIsSaving(false)
    }
  }

  if (isLoading) {
    return (
      <div className="min-h-screen bg-white dark:bg-gray-900">
        <Header />
        <div className="flex justify-center items-center py-20">
          <LoadingSpinner />
        </div>
      </div>
    )
  }

  if (error || !article) {
    return (
      <div className="min-h-screen bg-white dark:bg-gray-900">
        <Header />
        <div className="container mx-auto px-4 py-20 text-center">
          <p className="text-red-500 dark:text-red-400 mb-4">
            Article not found or error loading article.
          </p>
          <button
            onClick={() => router.push('/')}
            className="px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700"
          >
            Go Home
          </button>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-white dark:bg-gray-900">
      <Header />
      
      <article className="container mx-auto px-4 py-8 max-w-4xl">
        <button
          onClick={() => router.back()}
          className="mb-6 flex items-center gap-2 text-gray-600 dark:text-gray-400 hover:text-gray-900 dark:hover:text-white transition-colors"
        >
          <ArrowLeft className="w-5 h-5" />
          Back
        </button>

        {article.image_url && (
          <img
            src={article.image_url}
            alt={article.title}
            className="w-full h-64 md:h-96 object-cover rounded-lg mb-8"
          />
        )}

        <div className="mb-6">
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center gap-4 text-sm text-gray-500 dark:text-gray-400">
              {article.source_name && (
                <span className="font-semibold">{article.source_name}</span>
              )}
              {article.published_at && (
                <span>{format(new Date(article.published_at), 'MMM d, yyyy')}</span>
              )}
              {article.author && <span>By {article.author}</span>}
            </div>
            
            {user && (
              <button
                onClick={handleSave}
                disabled={isSaving}
                className={`flex items-center gap-2 px-4 py-2 rounded-lg transition-colors ${
                  article.is_saved
                    ? 'bg-primary-600 text-white'
                    : 'bg-gray-200 dark:bg-gray-700 text-gray-700 dark:text-gray-300 hover:bg-gray-300 dark:hover:bg-gray-600'
                }`}
              >
                <Bookmark className={`w-4 h-4 ${article.is_saved ? 'fill-current' : ''}`} />
                {article.is_saved ? 'Saved' : 'Save'}
              </button>
            )}
          </div>

          {article.category && (
            <span className="inline-block px-3 py-1 bg-primary-100 dark:bg-primary-900 text-primary-800 dark:text-primary-200 rounded-full text-sm mb-4">
              {article.category}
            </span>
          )}
        </div>

        <h1 className="text-3xl md:text-4xl font-bold text-gray-900 dark:text-white mb-6">
          {article.title}
        </h1>

        {article.summary && (
          <div className="bg-blue-50 dark:bg-blue-900/20 border-l-4 border-blue-500 p-4 mb-8 rounded-r-lg">
            <h2 className="font-semibold text-blue-900 dark:text-blue-200 mb-2">Summary</h2>
            <p className="text-blue-800 dark:text-blue-300">{article.summary}</p>
          </div>
        )}

        <div className="prose prose-lg dark:prose-invert max-w-none mb-8">
          <p className="text-gray-700 dark:text-gray-300 leading-relaxed whitespace-pre-wrap">
            {article.content || 'Full content not available. Click the link below to read more.'}
          </p>
        </div>

        <div className="flex items-center justify-between pt-8 border-t border-gray-200 dark:border-gray-700">
          <a
            href={article.url}
            target="_blank"
            rel="noopener noreferrer"
            className="flex items-center gap-2 px-6 py-3 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition-colors"
          >
            Read Full Article
            <ExternalLink className="w-4 h-4" />
          </a>

          <div className="text-sm text-gray-500 dark:text-gray-400">
            {article.view_count} views
          </div>
        </div>
      </article>
    </div>
  )
}

