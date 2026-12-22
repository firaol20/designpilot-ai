export const SPRINT = {
  name: 'Sprint 24',
  goal: 'Ship the new onboarding flow',
  daysLeft: 4,
  progress: 0.62,
}

export const MEMBERS = {
  maya: { name: 'Maya Okafor', initials: 'MO', color: '#6E8BFF' },
  tom: { name: 'Tom Becker', initials: 'TB', color: '#3FB950' },
  priya: { name: 'Priya Sharma', initials: 'PS', color: '#D29922' },
  dev: { name: 'Dev Patel', initials: 'DP', color: '#F778BA' },
}

export const PRIORITY = {
  urgent: { label: 'Urgent', className: 'bg-down/15 text-down border-down/30' },
  high: { label: 'High', className: 'bg-warn/15 text-warn border-warn/30' },
  medium: { label: 'Medium', className: 'bg-accent-soft text-accent border-accent/30' },
  low: { label: 'Low', className: 'bg-raised text-ink-soft border-border' },
}

export const TASKS = [
  { id: 'ORB-101', title: 'Fix checkout race condition on retry', priority: 'urgent', assignee: 'dev', labels: ['bug', 'payments'], column: 'in-progress' },
  { id: 'ORB-102', title: 'Design empty states for search results', priority: 'high', assignee: 'maya', labels: ['design'], column: 'in-progress' },
  { id: 'ORB-103', title: 'Add rate limiting to public API', priority: 'high', assignee: 'tom', labels: ['backend'], column: 'todo' },
  { id: 'ORB-104', title: 'Write onboarding email sequence copy', priority: 'medium', assignee: 'priya', labels: ['content'], column: 'todo' },
  { id: 'ORB-105', title: 'Migrate settings page to new tokens', priority: 'medium', assignee: null, labels: ['frontend'], column: 'todo' },
  { id: 'ORB-106', title: 'Set up error tracking alerts', priority: 'low', assignee: 'tom', labels: ['infra'], column: 'done' },
  { id: 'ORB-107', title: 'Audit contrast on dark surfaces', priority: 'medium', assignee: 'maya', labels: ['a11y'], column: 'done' },
  { id: 'ORB-108', title: 'Draft Q1 roadmap proposal', priority: 'low', assignee: 'priya', labels: ['planning'], column: 'done' },
]

export const COLUMNS = [
  { id: 'todo', title: 'To do', dot: 'bg-ink-faint' },
  { id: 'in-progress', title: 'In progress', dot: 'bg-accent' },
  { id: 'done', title: 'Done', dot: 'bg-up' },
]
