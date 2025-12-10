"use client"
import { useEffect, useRef, useState } from "react"

export default function ChatPanel({ roomId }){
  const wsRef = useRef(null)
  const [connected, setConnected] = useState(false)
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState("")

  useEffect(() => {
    const url = (window.location.protocol === 'https:' ? 'wss://' : 'ws://') + window.location.host.replace(/:\d+$/,'') + `/api/ws_agent/${roomId}`
    // NOTE: replace host path if backend is hosted on different host/port
    wsRef.current = new WebSocket(url)
    wsRef.current.onopen = () => setConnected(true)
    wsRef.current.onmessage = (ev) => {
      setMessages(prev => [...prev, {text: ev.data}])
    }
    wsRef.current.onclose = () => setConnected(false)
    return () => wsRef.current && wsRef.current.close()
  }, [roomId])

  function send(){
    if(!wsRef.current || wsRef.current.readyState !== WebSocket.OPEN) return
    wsRef.current.send(input)
    setMessages(prev => [...prev, {text: input, self: true}])
    setInput("")
  }

  return (
    <div className="flex flex-col h-full border rounded bg-white">
      <div className="p-3 border-b">Room {roomId} — {connected ? "Connected" : "Connecting..."}</div>
      <div className="flex-1 p-3 overflow-auto space-y-2">
        {messages.map((m,i) => (
          <div key={i} className={m.self ? "text-right text-blue-600" : "text-left text-gray-800"}>{m.text}</div>
        ))}
      </div>
      <div className="p-3 border-t flex gap-2">
        <input className="flex-1 border rounded px-3 py-2" value={input} onChange={(e)=>setInput(e.target.value)} placeholder="Type a message" />
        <button onClick={send} className="px-4 py-2 bg-blue-600 text-white rounded">Send</button>
      </div>
    </div>
  )
}
