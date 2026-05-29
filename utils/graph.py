from data.subjects import subjects


def can_study(subject, completed_topics):

    prerequisites = subjects[subject]["prerequisites"]

    for prereq in prerequisites:

        if prereq not in completed_topics:
            return False

    return True
