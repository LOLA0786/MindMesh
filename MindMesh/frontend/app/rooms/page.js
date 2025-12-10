import Link from 'next/link'
import RoomCard from '../../components/RoomCard'

export default async function RoomsPage() {
  // placeholder static rooms - replace with API call
  const rooms = [
    { id: 1, name: "AI Discussions", topic: "ai", mood: "curious" },
    { id: 2, name: "Product Ideas", topic: "startup", mood: "excited" },
    { id: 3, name: "Random", topic: "misc", mood: "chill" },
  ]

  return (
    <div>
      <h2 className="text-2xl font-semibold mb-4">Rooms</h2>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {rooms.map(r => <RoomCard key={r.id} room={r} />)}
      </div>
    </div>
  )
}
