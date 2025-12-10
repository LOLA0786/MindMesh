import { NextResponse } from 'next/server'

export async function GET(request) {
  // proxy to backend (assumes backend on same host:port)
  try {
    const res = await fetch(`${request.nextUrl.origin}/trending/keywords`)
    const data = await res.json()
    return NextResponse.json(data)
  } catch (e) {
    return NextResponse.json({keywords: []})
  }
}
