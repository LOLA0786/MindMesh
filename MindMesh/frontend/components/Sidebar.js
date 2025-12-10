import Link from 'next/link'

export default function Sidebar(){
  return (
    <aside className="w-72 bg-white border-r p-4 flex flex-col">
      <div className="mb-6">
        <h1 className="text-xl font-bold">MindMesh</h1>
      </div>
      <nav className="flex-1">
        <ul className="space-y-2">
          <li><Link href="/" className="text-sm hover:underline">Home</Link></li>
          <li><Link href="/rooms" className="text-sm hover:underline">Rooms</Link></li>
          <li><Link href="/trending" className="text-sm hover:underline">Trending</Link></li>
          <li><Link href="/auth" className="text-sm hover:underline">Sign in</Link></li>
        </ul>
      </nav>
      <div className="text-xs text-gray-500 mt-4">v0.1 • MVP</div>
    </aside>
  )
}
