import '../globals.css'
import Sidebar from '../../components/Sidebar'

export const metadata = {
  title: 'MindMesh',
  description: 'MindMesh — AI-driven social rooms'
}

export default function RootLayout({ children }) {
  return (
    <html>
      <body>
        <div className="flex h-screen">
          <Sidebar />
          <main className="flex-1 bg-gray-50 p-6 overflow-auto">
            {children}
          </main>
        </div>
      </body>
    </html>
  )
}
