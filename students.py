def add_students(database, names, subjects_list):
    if len(names) >= 2:
        for i in range(len(names)):
            database[names[i]] = set(subjects_list[i])
    return database

def add_scores(database, names, scores_list):
    if len(names) >= 2:
        for i in range(len(names)):
            database[names[i]] = scores_list[i]
    return database

def main():
    roster = {
        "Amara": ["Math", "Calculus", "Science"],
        "Leo": ["Science", "Geology", "AI"]
    }

    updated_roster = add_students(
        roster, 
        ["Alice", "Jake", "Sophia"],
        [
            ["Geometry", "Math", "Science"],
            ["PE", "Geology", "AI"],
            ["Physics", "Chemistry"]
        ]
    )

    student_scores = {
        "Amara": [92, 88, 95],     
        "Leo": [70, 65, 80]
    }

    updated_scores = add_scores(
        student_scores,
        ["Alice", "Jake", "Sophia"],
        [
            [91, 81, 98],
            [85, 82, 99],
            [94, 90]
        ]
    )

    all_student_scores = {name: round(sum(scores) / len(scores), 2) for name, scores in student_scores.items()}
    high_achievers = {name: round(sum(scores) / len(scores), 2) for name, scores in student_scores.items() if (sum(scores) / len(scores)) > 80}

    print(all_student_scores)
    print(updated_roster)
    print(high_achievers)

if __name__ == "__main__":
    main()
