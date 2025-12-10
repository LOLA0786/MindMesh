import Link from 'next/link'

export default function RoomCard({ room }){
  return (
    <Link href={`/rooms/${room.id}`} className="block p-4 bg-white rounded shadow-sm hover:shadow-md">
      <h3 className="font-semibold">{room.name}</h3>
      <p className="text-sm text-gray-500">Topic: {room.topic} • Mood: {room.mood}</p>
    </Link>
  )
}
