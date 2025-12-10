"use client"
import { useEffect, useState, useRef } from "react"
import { useRouter } from "next/navigation"
import ChatPanel from '../../../components/ChatPanel'

export default function RoomPage({ params }) {
  const { id } = params
  return (
    <div className="h-full flex flex-col">
      <h2 className="text-2xl font-semibold mb-2">Room {id}</h2>
      <div className="flex-1">
        <ChatPanel roomId={id} />
      </div>
    </div>
  )
}
