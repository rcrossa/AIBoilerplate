/**
 * Chat API service for communicating with the backend.
 */

export interface ChatRequest {
  message: string
}

export interface ChatResponse {
  response: string
  actions_taken: string[]
  status: string
  screenshot_url?: string
  visited_url?: string
}

/**
 * Send a message to the chat API.
 * 
 * @param message - User message to process
 * @returns ChatResponse from the backend
 */
export async function sendMessage(message: string): Promise<ChatResponse> {
  const response = await fetch('/api/v1/chat', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ message }),
  })

  if (!response.ok) {
    throw new Error(`API error: ${response.statusText}`)
  }

  return response.json()
}
