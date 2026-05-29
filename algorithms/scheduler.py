from algorithms.learning_rate import calculate_required_hours


DAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]


def create_final_schedule(subjects, learning_rates, ga_schedule):

    timetable = {}

    subject_list = list(subjects.keys())

    subject_index = 0

    for i in range(7):

        day = DAYS[i]

        hours_available = ga_schedule[i]

        current_subject = subject_list[
            subject_index % len(subject_list)
        ]

        required_hours = calculate_required_hours(
            current_subject,
            learning_rates[current_subject]
        )

        timetable[day] = {
            "subject": current_subject,
            "study_hours": min(hours_available, required_hours)
        }

        subject_index += 1

    return timetable
