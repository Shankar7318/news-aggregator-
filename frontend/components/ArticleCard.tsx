'use client'

import Link from 'next/link'
import Image from 'next/image'
import { format } from 'date-fns'
import { Bookmark, ExternalLink } from 'lucide-react'
import { useAuth } from '@/contexts/AuthContext'
import type { Article } from '@/types'
import { useState } from 'react'

interface ArticleCardProps {
  article: Article
}

export default function ArticleCard({ article }: ArticleCardProps) {
  const { user, saveArticle, unsaveArticle } = useAuth()
  const [isSaving, setIsSaving] = useState(false)
  const [isSaved, setIsSaved] = useState(article.is_saved || false)

  const handleSave = async (e: React.MouseEvent) => {
    e.preventDefault()
    e.stopPropagation()
    
    if (!user) return
    
    setIsSaving(true)
    try {
      if (isSaved) {
        await unsaveArticle(article.id)
        setIsSaved(false)
      } else {
        await saveArticle(article.id)
        setIsSaved(true)
      }
    } catch (error) {
      console.error('Error saving article:', error)
    } finally {
      setIsSaving(false)
    }
  }

  return (
    <Link href={`/article/${article.id}`}>
      <article className="bg-white dark:bg-gray-800 rounded-lg shadow-md hover:shadow-xl transition-all duration-300 overflow-hidden group cursor-pointer h-full flex flex-col animate-slide-up">
        {article.image_url ? (
          <div className="relative w-full h-48 overflow-hidden">
            <Image
              src={article.image_url}
              alt={article.title}
              fill
              className="object-cover group-hover:scale-105 transition-transform duration-300"
              sizes="(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 33vw"
              onError={(e) => {
                // Hide image on error
                e.currentTarget.style.display = 'none'
              }}
            />
            {user && (
              <button
                onClick={handleSave}
                disabled={isSaving}
                className={`absolute top-2 right-2 p-2 rounded-full backdrop-blur-sm transition-colors ${
                  isSaved
                    ? 'bg-primary-600 text-white'
                    : 'bg-white/80 dark:bg-gray-800/80 text-gray-700 dark:text-gray-300 hover:bg-primary-600 hover:text-white'
                }`}
              >
                <Bookmark className={`w-4 h-4 ${isSaved ? 'fill-current' : ''}`} />
              </button>
            )}
          </div>
        ) : (
          <div className="relative w-full h-48 bg-gradient-to-br from-primary-100 to-primary-200 dark:from-primary-900 dark:to-primary-800 flex items-center justify-center">
            <span className="text-primary-600 dark:text-primary-300 text-4xl font-bold">
              {article.title.charAt(0).toUpperCase()}
            </span>
            {user && (
              <button
                onClick={handleSave}
                disabled={isSaving}
                className={`absolute top-2 right-2 p-2 rounded-full backdrop-blur-sm transition-colors ${
                  isSaved
                    ? 'bg-primary-600 text-white'
                    : 'bg-white/80 dark:bg-gray-800/80 text-gray-700 dark:text-gray-300 hover:bg-primary-600 hover:text-white'
                }`}
              >
                <Bookmark className={`w-4 h-4 ${isSaved ? 'fill-current' : ''}`} />
              </button>
            )}
          </div>
        )}

        <div className="p-6 flex-1 flex flex-col">
          <div className="flex items-center gap-2 mb-2 text-sm text-gray-500 dark:text-gray-400">
            {article.source_name && (
              <span className="font-semibold">{article.source_name}</span>
            )}
            {article.published_at && (
              <>
                <span>•</span>
                <span>{format(new Date(article.published_at), 'MMM d, yyyy')}</span>
              </>
            )}
          </div>

          {article.category && (
            <span className="inline-block px-2 py-1 bg-primary-100 dark:bg-primary-900 text-primary-800 dark:text-primary-200 rounded text-xs mb-3 w-fit">
              {article.category}
            </span>
          )}

          <h2 className="text-xl font-bold text-gray-900 dark:text-white mb-3 line-clamp-2 group-hover:text-primary-600 dark:group-hover:text-primary-400 transition-colors">
            {article.title}
          </h2>

          {article.summary && (
            <p className="text-gray-600 dark:text-gray-300 text-sm mb-4 line-clamp-3 flex-1">
              {article.summary}
            </p>
          )}

          <div className="flex items-center justify-between mt-auto pt-4 border-t border-gray-200 dark:border-gray-700">
            <span className="text-xs text-gray-500 dark:text-gray-400">
              {article.view_count} views
            </span>
            <ExternalLink className="w-4 h-4 text-gray-400 group-hover:text-primary-600 dark:group-hover:text-primary-400 transition-colors" />
          </div>
        </div>
      </article>
    </Link>
  )
}

