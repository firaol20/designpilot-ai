import SwiftUI

// DesignPilot worked example — native iOS, SwiftUI.
// "Steady" habit detail screen. iOS HIG conventions: large title,
// grouped inset list, system materials, Dynamic Type, Reduce Motion.
// See design-system.md for the design decisions behind each choice.

struct Habit: Identifiable {
    let id = UUID()
    let name: String
    let streak: Int
    let bestStreak: Int
    let weekDone: [Bool] // Mon–Sun
    let reminderHour: Int
    var isActive: Bool
}

struct HabitDetailView: View {
    @State private var habit: Habit
    @Environment(\.dynamicTypeSize) private var dynamicTypeSize
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    init(habit: Habit) { _habit = State(initialValue: habit) }

    private let weekdays = ["M", "T", "W", "T", "F", "S", "S"]

    var body: some View {
        List {
            // MARK: Hero — streak ring
            Section {
                VStack(spacing: 12) {
                    ZStack {
                        Circle()
                            .stroke(Color(.systemGray5), lineWidth: 10)
                        Circle()
                            .trim(from: 0, to: ringFraction)
                            .stroke(
                                habit.isActive ? Color.green : Color.orange,
                                style: StrokeStyle(lineWidth: 10, lineCap: .round)
                            )
                            .rotationEffect(.degrees(-90))
                            .animation(reduceMotion ? nil : .spring(response: 0.5), value: habit.isActive)
                        VStack(spacing: 2) {
                            Text("\(habit.streak)")
                                .font(.system(.title, design: .rounded).bold())
                                .monospacedDigit()
                            Text("day streak")
                                .font(.footnote)
                                .foregroundStyle(.secondary)
                        }
                    }
                    .frame(width: 140, height: 140)
                    .accessibilityElement(children: .ignore)
                    .accessibilityLabel("Current streak: \(habit.streak) days")

                    Text(habit.name)
                        .font(.headline)
                    Text(habit.isActive ? "Active — keep it going" : "Paused — resume when ready")
                        .font(.subheadline)
                        .foregroundStyle(.secondary)
                }
                .frame(maxWidth: .infinity)
                .padding(.vertical, 8)
                .listRowBackground(Color.clear)
            }

            // MARK: This week
            Section("This week") {
                HStack(spacing: 0) {
                    ForEach(Array(habit.weekDone.enumerated()), id: \.offset) { i, done in
                        VStack(spacing: 6) {
                            Text(weekdays[i])
                                .font(.caption)
                                .foregroundStyle(.secondary)
                            Image(systemName: done ? "checkmark.circle.fill" : "circle")
                                .font(.title3)
                                .foregroundStyle(done ? .green : .secondary)
                                .accessibilityLabel(done ? "Completed" : "Not completed")
                        }
                        .frame(maxWidth: .infinity)
                    }
                }
                .padding(.vertical, 4)
            }

            // MARK: Stats
            Section("Stats") {
                LabeledContent("Best streak", value: "\(habit.bestStreak) days")
                LabeledContent("This week", value: "\(habit.weekDone.filter { $0 }.count) of 7")
            }

            // MARK: Controls
            Section {
                Toggle("Daily reminder", isOn: .constant(true))
                LabeledContent("Reminder time", value: "9:00 AM")
            } header: {
                Text("Reminder")
            } footer: {
                Text("Gentle nudge — never a guilt trip.")
            }

            Section {
                Button(role: .destructive) {
                    // Archive action
                } label: {
                    Text("Archive habit")
                }
            }
        }
        .navigationTitle("Habit")
        .navigationBarTitleDisplayMode(.large)
        .scrollContentBackground(.hidden)
        .background(Color(.systemGroupedBackground))
    }

    private var ringFraction: CGFloat {
        let done = habit.weekDone.filter { $0 }.count
        return CGFloat(done) / 7.0
    }
}

#Preview {
    NavigationStack {
        HabitDetailView(habit: Habit(
            name: "Morning walk",
            streak: 12,
            bestStreak: 21,
            weekDone: [true, true, true, false, true, true, false],
            reminderHour: 9,
            isActive: true
        ))
    }
}
