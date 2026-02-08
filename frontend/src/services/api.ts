import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

interface SendMessageRequest {
  message: string;
}

interface SendMessageResponse {
  conversation_id: number;
  response: string;
  tool_calls: any[];
}

/**
 * Sends a message to the backend chat endpoint
 * @param userId The ID of the user
 * @param message The message to send
 * @param conversationId Optional conversation ID for context
 * @returns Promise resolving to the response from the backend
 */
export const sendMessage = async (
  userId: string,
  message: string,
  conversationId?: number | null
): Promise<SendMessageResponse> => {
  try {
    const response = await axios.post<SendMessageResponse>(
      `${API_BASE_URL}/api/${userId}/chat`,
      { message },
      {
        headers: {
          'Content-Type': 'application/json',
        },
      }
    );

    return response.data;
  } catch (error) {
    console.error('Error sending message:', error);
    throw error;
  }
};