import Avatar from './Avatar.jsx'
import { PRIORITY, MEMBERS } from '../data.js'

export default function TaskCard({ task }) {
  const p = PRIORITY[task.priority]
  const assignee = task.assignee ? MEMBERS[task.assignee] : null

  return (
    <article className="rounded-lg border border-border bg-raised p-3 transition-colors hover:border-ink-faint">
      <div className="mb-2 flex items-start justify-between gap-2">
        <span className="font-mono text-[11px] text-ink-faint">{task.id}</span>
        <span className={`rounded border px-1.5 py-0.5 text-[10px] font-bold uppercase tracking-wide ${p.className}`}>
          {p.label}
        </span>
      </div>
      <h3 className="mb-3 text-[13.5px] font-semibold leading-snug text-ink">{task.title}</h3>
      <div className="flex items-center justify-between">
        <div className="flex gap-1">
          {task.labels.map(l => (
            <span key={l} className="rounded bg-surface px-1.5 py-0.5 text-[10.5px] font-medium text-ink-soft">
              {l}
            </span>
          ))}
        </div>
        <Avatar member={assignee} size="sm" />
      </div>
    </article>
  )
}
