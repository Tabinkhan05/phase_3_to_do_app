import React, { useState, useRef, useEffect } from 'react';
import {
  MainContainer,
  ChatContainer,
  MessageList,
  Message,
  MessageInput,
  ConversationHeader,
  Conversation,
} from '@chatscope/chat-ui-kit-react';
import '@chatscope/chat-ui-kit-styles/dist/default/styles.min.css';
import { sendMessage } from '../services/api';

interface MessageItem {
  id: string;
  message: string;
  sender: 'user' | 'assistant';
  timestamp: Date;
  toolCalls?: any[];
}

const ChatInterface: React.FC = () => {
  const [messages, setMessages] = useState<MessageItem[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [conversationId, setConversationId] = useState<number | null>(null);
  const messageListRef = useRef<any>(null);

  // Mock user ID - in a real app, this would come from authentication
  const userId = 'user-123';

  const handleSend = async (message: string) => {
    if (!message.trim() || isLoading) return;

    // Add user message to the chat
    const userMessage: MessageItem = {
      id: Date.now().toString(),
      message,
      sender: 'user',
      timestamp: new Date(),
    };

    setMessages(prev => [...prev, userMessage]);
    setIsLoading(true);

    try {
      // Send message to backend
      const response = await sendMessage(userId, message, conversationId);

      // Update conversation ID if it's the first message
      if (!conversationId) {
        setConversationId(response.conversation_id);
      }

      // Add assistant response to the chat
      const assistantMessage: MessageItem = {
        id: `assistant-${Date.now()}`,
        message: response.response,
        sender: 'assistant',
        timestamp: new Date(),
        toolCalls: response.tool_calls,
      };

      setMessages(prev => [...prev, assistantMessage]);
    } catch (error) {
      console.error('Error sending message:', error);
      
      // Add error message to the chat
      const errorMessage: MessageItem = {
        id: `error-${Date.now()}`,
        message: 'Sorry, there was an error processing your request.',
        sender: 'assistant',
        timestamp: new Date(),
      };

      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  // Scroll to bottom when messages change
  useEffect(() => {
    if (messageListRef.current) {
      messageListRef.current.scrollTop = messageListRef.current.scrollHeight;
    }
  }, [messages]);

  return (
    <div style={{ position: 'relative', width: '100%', height: '80vh' }}>
      <MainContainer>
        <ChatContainer>
          <ConversationHeader>
            <ConversationHeader.Content userName="Todo Assistant" />
          </ConversationHeader>
          
          <MessageList ref={messageListRef}>
            {messages.map((msg) => (
              <Message 
                key={msg.id} 
                model={{
                  message: msg.message,
                  sender: msg.sender,
                  direction: msg.sender === 'user' ? 'outgoing' : 'incoming',
                  position: 'normal'
                }}
              >
                {msg.toolCalls && msg.toolCalls.length > 0 && (
                  <Message.Footer>
                    <div style={{ marginTop: '5px', fontSize: '0.8em', color: '#666' }}>
                      Tool calls: {msg.toolCalls.length}
                    </div>
                  </Message.Footer>
                )}
              </Message>
            ))}
            
            {isLoading && (
              <Message 
                model={{
                  message: "Thinking...",
                  sender: 'assistant',
                  direction: 'incoming',
                  position: 'normal'
                }}
              />
            )}
          </MessageList>
          
          <MessageInput
            placeholder="Type a message..."
            onSend={handleSend}
            disabled={isLoading}
          />
        </ChatContainer>
      </MainContainer>
    </div>
  );
};

export default ChatInterface;