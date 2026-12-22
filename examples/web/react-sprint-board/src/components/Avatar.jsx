export default function Avatar({ member, size = 'md' }) {
  if (!member) {
    return (
      <span
        className={`inline-flex items-center justify-center rounded-full border border-dashed border-border text-ink-faint ${sizeClasses[size]}`}
        title="Unassigned"
        aria-label="Unassigned"
      >
        ?
      </span>
    )
  }
  const sizes = { sm: 'h-6 w-6 text-[10px]', md: 'h-8 w-8 text-xs', lg: 'h-10 w-10 text-sm' }
  return (
    <span
      className={`inline-flex items-center justify-center rounded-full font-bold text-white ${sizes[size]}`}
      style={{ backgroundColor: member.color }}
      title={member.name}
      aria-label={member.name}
    >
      {member.initials}
    </span>
  )
}

const sizeClasses = { sm: 'h-6 w-6 text-[10px]', md: 'h-8 w-8 text-xs', lg: 'h-10 w-10 text-sm' }
