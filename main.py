from algorithms.reinforcement import ReinforcementScheduler
from algorithms.genetic import GeneticAlgorithm
from algorithms.learning_rate import update_learning_rate
from algorithms.scheduler import create_final_schedule

from data.subjects import subjects
from data.student import student


print("\nTRAINING RL MODEL...\n")

rl = ReinforcementScheduler()

rl.train()

best_slots = rl.get_best_slots()

print("Best study slots:")
print(best_slots)


print("\nRUNNING GENETIC ALGORITHM...\n")

ga = GeneticAlgorithm()

best_schedule = ga.run()

print("Best weekly study hours:")
print(best_schedule)


print("\nUPDATING LEARNING RATES...\n")

for subject in student["scores"]:

    score = student["scores"][subject]

    current_lr = student["learning_rate"][subject]

    updated_lr = update_learning_rate(
        subject,
        score,
        current_lr
    )

    student["learning_rate"][subject] = updated_lr

    print(subject, updated_lr)


print("\nGENERATING FINAL TIMETABLE...\n")

final_schedule = create_final_schedule(
    subjects,
    student["learning_rate"],
    best_schedule
)

for day in final_schedule:

    print(day)

    print(final_schedule[day])

    print()
