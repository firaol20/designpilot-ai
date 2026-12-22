import { SPRINT, MEMBERS } from '../data.js'
import Avatar from './Avatar.jsx'

export default function Header() {
  const pct = Math.round(SPRINT.progress * 100)
  return (
    <header className="border-b border-border bg-surface px-6 py-4">
      <div className="mx-auto flex max-w-[1400px] flex-wrap items-center gap-x-8 gap-y-3">
        <div className="flex items-center gap-3">
          <span className="flex h-9 w-9 items-center justify-center rounded-lg bg-accent text-[15px] font-black text-white">O</span>
          <div>
            <h1 className="text-[15px] font-bold text-ink">{SPRINT.name}</h1>
            <p className="text-[12px] text-ink-soft">{SPRINT.goal}</p>
          </div>
        </div>
        <div className="flex items-center gap-3">
          <div className="h-2 w-40 overflow-hidden rounded-full bg-raised" role="progressbar" aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100} aria-label="Sprint progress">
            <div className="h-full rounded-full bg-accent transition-all" style={{ width: `${pct}%` }} />
          </div>
          <span className="text-[12px] font-bold text-ink-soft">{pct}% · {SPRINT.daysLeft}d left</span>
        </div>
        <div className="ml-auto flex items-center gap-2">
          {Object.values(MEMBERS).map(m => <Avatar key={m.initials} member={m} size="sm" />)}
        </div>
      </div>
    </header>
  )
}
