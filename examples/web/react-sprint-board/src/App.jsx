import { useState } from 'react'
import Header from './components/Header.jsx'
import BoardColumn from './components/BoardColumn.jsx'
import { COLUMNS, TASKS } from './data.js'

export default function App() {
  const [tasks] = useState(TASKS)

  return (
    <div className="min-h-screen bg-canvas">
      <Header />
      <main className="mx-auto max-w-[1400px] px-6 py-6">
        <div className="flex gap-5 overflow-x-auto pb-4">
          {COLUMNS.map(col => (
            <BoardColumn
              key={col.id}
              column={col}
              tasks={tasks.filter(t => t.column === col.id)}
            />
          ))}
        </div>
      </main>
    </div>
  )
}
