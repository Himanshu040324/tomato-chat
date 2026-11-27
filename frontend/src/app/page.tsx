"use client";

import { useEffect, useRef, useState } from "react";
import type { FormEvent } from "react";

type Message = {
  id: string;
  role: "user" | "assistant";
  content: string;
  timestamp: string;
  status: "thinking" | "streaming" | "complete" | "error";
};

function getTime() {
  return new Date().toLocaleTimeString([], {
    hour: "2-digit",
    minute: "2-digit",
  });
}

export default function Home() {
  const [message, setMessage] = useState("");
  const [conversationId, setConversationId] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const [messages, setMessages] = useState<Message[]>([
    {
      id: "welcome",
      role: "assistant",
      content: "Hello! Welcome to Tomato. How can I help you today?",
      timestamp: "",
      status: "complete",
    },
  ]);

  const bottomRef = useRef<HTMLDivElement>(null);

  // Automatically scroll to the latest message
  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  async function handleSend(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();

    const userMessage = message.trim();

    if (!userMessage || loading) return;

    const assistantId = crypto.randomUUID();

    setMessages((prev) => [
      ...prev,
      {
        id: crypto.randomUUID(),
        role: "user",
        content: userMessage,
        timestamp: getTime(),
        status: "complete",
      },
      {
        id: assistantId,
        role: "assistant",
        content: "",
        timestamp: getTime(),
        status: "thinking",
      },
    ]);

    setMessage("");
    setLoading(true);

    try {
      const response = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/chat/stream`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            message: userMessage,
            conversation_id: conversationId,
          }),
        },
      );

      if (!response.ok) {
        throw new Error("Failed to get response from server");
      }

      const newConversationId = response.headers.get("X-Conversation-ID");

      if (newConversationId) {
        setConversationId(newConversationId);
      }

      if (!response.body) {
        throw new Error("Streaming is not supported by this response");
      }

      const reader = response.body.getReader();
      const decoder = new TextDecoder();

      while (true) {
        const { done, value } = await reader.read();

        if (done) break;

        const chunk = decoder.decode(value, { stream: true });

        if (chunk) {
          setMessages((prev) =>
            prev.map((msg) =>
              msg.id === assistantId
                ? {
                    ...msg,
                    content: msg.content + chunk,
                    status: "streaming",
                  }
                : msg,
            ),
          );
        }
      }

      const remaining = decoder.decode();

      setMessages((prev) =>
        prev.map((msg) =>
          msg.id === assistantId
            ? {
                ...msg,
                content: msg.content + remaining,
                status: "complete",
              }
            : msg,
        ),
      );
    } catch (error) {
      console.error("Chat error:", error);

      setMessages((prev) =>
        prev.map((msg) =>
          msg.id === assistantId
            ? {
                ...msg,
                content:
                  msg.content ||
                  "Sorry, something went wrong. Please try again.",
                status: "error",
              }
            : msg,
        ),
      );
    } finally {
      setLoading(false);
    }
  }

  function handleNewConversation() {
    if (loading) return;

    setConversationId(null);
    setMessages([
      {
        id: crypto.randomUUID(),
        role: "assistant",
        content: "Hello! Welcome to Tomato. How can I help you today?",
        timestamp: getTime(),
        status: "complete",
      },
    ]);
  }

  return (
    <main className="min-h-screen bg-gray-100 flex items-center justify-center p-4">
      <div className="w-full max-w-2xl h-[80vh] bg-white rounded-2xl shadow-lg flex flex-col overflow-hidden">
        <header className="bg-red-600 text-white p-5 flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-bold">Tomato AI</h1>
            <p className="text-sm text-red-100">Your food ordering assistant</p>
          </div>

          <button
            type="button"
            onClick={handleNewConversation}
            disabled={loading}
            className="bg-white text-red-600 px-4 py-2 rounded-lg text-sm font-medium hover:bg-red-100 cursor-pointer disabled:opacity-50 disabled:cursor-not-allowed"
          >
            New Conversation
          </button>
        </header>

        <section className="flex-1 p-5 overflow-y-auto space-y-4">
          {messages.map((msg) => (
            <div
              key={msg.id}
              className={`max-w-[85%] ${
                msg.role === "user" ? "ml-auto" : "mr-auto"
              }`}
            >
              <div
                className={`p-4 rounded-xl whitespace-pre-wrap ${
                  msg.role === "user"
                    ? "bg-red-600 text-white"
                    : "bg-gray-100 text-gray-900"
                }`}
              >
                {msg.status === "thinking" ? (
                  <span className="text-gray-500">
                    Tomato AI is thinking...
                  </span>
                ) : (
                  msg.content
                )}
              </div>

              <div
                className={`flex gap-2 text-xs text-gray-500 mt-1 ${
                  msg.role === "user" ? "justify-end" : "justify-start"
                }`}
              >
                {msg.timestamp && <span>{msg.timestamp}</span>}

                {msg.status === "streaming" && <span>• Generating...</span>}
                {msg.status === "complete" && msg.role === "assistant" && (
                  <span>• Completed</span>
                )}
                {msg.status === "error" && <span>• Failed</span>}
              </div>
            </div>
          ))}

          <div ref={bottomRef} />
        </section>

        <form onSubmit={handleSend} className="border-t p-4 flex gap-3">
          <input
            type="text"
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            placeholder="Type your message..."
            disabled={loading}
            className="flex-1 border rounded-xl px-4 py-3 outline-none focus:ring-2 focus:ring-red-500 disabled:opacity-50"
          />

          <button
            type="submit"
            disabled={loading || !message.trim()}
            className="bg-red-600 text-white px-6 py-3 rounded-xl hover:bg-red-700 cursor-pointer disabled:opacity-50 disabled:cursor-not-allowed"
          >
            Send
          </button>
        </form>
      </div>
    </main>
  );
}
