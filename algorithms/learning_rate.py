from data.subjects import subjects


def update_learning_rate(subject, score, current_lr):

    if score >= 70:
        current_lr -= 0.1

    elif score <= 40:
        current_lr += 0.1

    if current_lr < 0.5:
        current_lr = 0.5

    if current_lr > 2:
        current_lr = 2

    return round(current_lr, 2)


def calculate_required_hours(subject, learning_rate):

    avg_hours = subjects[subject]["avg_hours"]

    return round(avg_hours * learning_rate, 2)
