import TaskCard from './TaskCard.jsx'

export default function BoardColumn({ column, tasks }) {
  return (
    <section className="flex w-72 shrink-0 flex-col" aria-label={column.title}>
      <header className="mb-3 flex items-center gap-2 px-1">
        <span className={`h-2 w-2 rounded-full ${column.dot}`} aria-hidden="true" />
        <h2 className="text-[13px] font-bold uppercase tracking-wider text-ink-soft">{column.title}</h2>
        <span className="ml-auto rounded-full bg-raised px-2 py-0.5 text-[11px] font-bold text-ink-soft">
          {tasks.length}
        </span>
      </header>
      <div className="flex flex-1 flex-col gap-2.5">
        {tasks.map(t => <TaskCard key={t.id} task={t} />)}
        {tasks.length === 0 && (
          <div className="rounded-lg border border-dashed border-border p-4 text-center text-[12px] text-ink-faint">
            No tasks
          </div>
        )}
      </div>
    </section>
  )
}
