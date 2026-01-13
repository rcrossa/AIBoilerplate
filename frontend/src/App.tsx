import React, { useState, useEffect } from 'react'
import { sendMessage, ChatResponse } from './services/chat'

function App() {
  const [message, setMessage] = useState('')
  const [chatHistory, setChatHistory] = useState<Array<{user: string, assistant: ChatResponse}>>([])
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState('')
  const [currentUrl, setCurrentUrl] = useState('about:blank')

  // Update iframe when visited_url changes
  useEffect(() => {
    if (chatHistory.length > 0) {
      const lastMessage = chatHistory[chatHistory.length - 1]
      if (lastMessage.assistant.visited_url) {
        setCurrentUrl(lastMessage.assistant.visited_url)
      }
    }
  }, [chatHistory])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    
    if (!message.trim()) return

    const userMessage = message
    setMessage('') // Clear input immediately
    setIsLoading(true)
    setError('')
    
    try {
      const result = await sendMessage(userMessage)
      setChatHistory(prev => [...prev, { user: userMessage, assistant: result }])
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred')
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="h-screen flex bg-gray-50">
      {/* Left Panel - Chat Interface */}
      <div className="w-96 bg-white border-r border-gray-200 flex flex-col">
        {/* Header */}
        <div className="p-4 border-b border-gray-200 bg-gradient-to-r from-purple-600 to-indigo-600">
          <h1 className="text-xl font-bold text-white flex items-center gap-2">
            🤖 autocompletecv
          </h1>
          <p className="text-purple-100 text-sm mt-1">AI Browser Assistant</p>
        </div>

        {/* Chat History */}
        <div className="flex-1 overflow-y-auto p-4 space-y-4">
          {chatHistory.length === 0 && (
            <div className="text-center text-gray-500 mt-8">
              <p className="text-sm">Try commands like:</p>
              <ul className="text-xs mt-2 space-y-1">
                <li>"Open google.com"</li>
                <li>"Navigate to infobae.com"</li>
                <li>"Go to github.com"</li>
              </ul>
            </div>
          )}
          
          {chatHistory.map((chat, index) => (
            <div key={index} className="space-y-2">
              {/* User Message */}
              <div className="flex justify-end">
                <div className="bg-purple-600 text-white rounded-lg px-4 py-2 max-w-xs">
                  <p className="text-sm">{chat.user}</p>
                </div>
              </div>
              
              {/* Assistant Response */}
              <div className="flex justify-start">
                <div className="bg-gray-100 rounded-lg px-4 py-2 max-w-xs">
                  <p className="text-sm text-gray-800">{chat.assistant.response}</p>
                  
                  {chat.assistant.actions_taken.length > 0 && (
                    <div className="mt-2 flex flex-wrap gap-1">
                      {chat.assistant.actions_taken.map((action, i) => (
                        <span
                          key={i}
                          className="px-2 py-0.5 bg-blue-100 text-blue-700 rounded text-xs"
                        >
                          {action}
                        </span>
                      ))}
                    </div>
                  )}
                </div>
              </div>
            </div>
          ))}
          
          {isLoading && (
            <div className="flex justify-start">
              <div className="bg-gray-100 rounded-lg px-4 py-2">
                <div className="flex items-center gap-2">
                  <svg className="animate-spin h-4 w-4 text-purple-600" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                  </svg>
                  <span className="text-sm text-gray-600">Processing...</span>
                </div>
              </div>
            </div>
          )}

          {error && (
            <div className="bg-red-50 border border-red-200 rounded-lg p-3">
              <p className="text-sm text-red-700">{error}</p>
            </div>
          )}
        </div>

        {/* Input Area */}
        <div className="p-4 border-t border-gray-200 bg-white">
          <form onSubmit={handleSubmit} className="flex gap-2">
            <input
              type="text"
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              placeholder="Type a command..."
              disabled={isLoading}
              className="flex-1 px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent text-sm disabled:bg-gray-100"
            />
            <button
              type="submit"
              disabled={isLoading || !message.trim()}
              className="bg-purple-600 text-white px-4 py-2 rounded-lg hover:bg-purple-700 transition-colors disabled:opacity-50 disabled:cursor-not-allowed text-sm font-medium"
            >
              Send
            </button>
          </form>
        </div>
      </div>

      {/* Right Panel - Browser View */}
      <div className="flex-1 flex flex-col bg-gray-100">
        {/* Browser Header */}
        <div className="bg-white border-b border-gray-200 p-3 flex items-center gap-2">
          <div className="flex items-center gap-2 flex-1">
            <div className="flex gap-1.5">
              <div className="w-3 h-3 rounded-full bg-red-500"></div>
              <div className="w-3 h-3 rounded-full bg-yellow-500"></div>
              <div className="w-3 h-3 rounded-full bg-green-500"></div>
            </div>
            <div className="flex-1 bg-gray-100 rounded-lg px-3 py-1.5">
              <p className="text-sm text-gray-700 truncate">{currentUrl}</p>
            </div>
          </div>
        </div>

        {/* Browser Content */}
        <div className="flex-1 relative">
          {currentUrl === 'about:blank' ? (
            <div className="absolute inset-0 flex items-center justify-center">
              <div className="text-center text-gray-400">
                <svg className="w-24 h-24 mx-auto mb-4 opacity-20" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 12a9 9 0 01-9 9m9-9a9 9 0 00-9-9m9 9H3m9 9a9 9 0 01-9-9m9 9c1.657 0 3-4.03 3-9s-1.343-9-3-9m0 18c-1.657 0-3-4.03-3-9s1.343-9 3-9m-9 9a9 9 0 019-9" />
                </svg>
                <p className="text-lg font-medium">No website loaded</p>
                <p className="text-sm mt-2">Ask me to open a website to get started</p>
              </div>
            </div>
          ) : (
            <iframe
              src={currentUrl}
              className="w-full h-full border-0"
              title="Browser View"
              sandbox="allow-same-origin allow-scripts allow-popups allow-forms"
            />
          )}
        </div>
      </div>
    </div>
  )
}

export default App
