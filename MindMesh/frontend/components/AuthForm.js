'use client'
import { useState } from 'react'

export default function AuthForm(){
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [msg, setMsg] = useState(null)

  async function submit(e){
    e.preventDefault()
    try {
      const r = await fetch('/api/auth/register', {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify({username, password})
      })
      const j = await r.json()
      if(r.ok) {
        setMsg('Registered — token received (store it)')
      } else {
        setMsg(j.detail || JSON.stringify(j))
      }
    } catch (err) {
      setMsg(String(err))
    }
  }

  return (
    <form onSubmit={submit} className="space-y-3">
      <input className="w-full border rounded px-3 py-2" placeholder="username" value={username} onChange={e=>setUsername(e.target.value)} />
      <input type="password" className="w-full border rounded px-3 py-2" placeholder="password" value={password} onChange={e=>setPassword(e.target.value)} />
      <div className="flex items-center gap-2">
        <button className="px-4 py-2 bg-blue-600 text-white rounded">Register</button>
        <div className="text-sm text-gray-600">{msg}</div>
      </div>
    </form>
  )
}
