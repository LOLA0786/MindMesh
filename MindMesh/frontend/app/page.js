import Link from 'next/link'

export default function Home() {
  return (
    <div>
      <h1 className="text-3xl font-bold mb-4">MindMesh</h1>
      <p className="mb-6">Welcome to the MindMesh frontend. Choose a room or view trending topics.</p>
      <div className="space-x-3">
        <Link href="/rooms" className="px-4 py-2 bg-blue-600 text-white rounded">Rooms</Link>
        <Link href="/trending" className="px-4 py-2 bg-green-600 text-white rounded">Trending</Link>
      </div>
    </div>
  )
}
