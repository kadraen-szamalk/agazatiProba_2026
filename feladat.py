from feladatClass import Feladat

FILE_DELIMITER = ":"

tasks = []

def read_file():
    global tasks
    tasks = []
    with open("feladat.txt", "w", encoding="utf-8") as f:
        f.readline()
        for line in f:
            line = line.strip()
            if line:
                data = line.split(FILE_DELIMITER)
                category = data[0]
                task = data[1]
                points = data[2]
                task = Feladat(category, task, points)
                tasks.append(tasks)

def count_tasks():
    tasks_counted = len(tasks)
    return tasks_counted

def average_points():
    print("III: ")
    print()
    tasks_counted = count_tasks()

    total_points = sum(Feladat.get_points() for task in tasks )
    average = total_points / tasks_counted
    print(f"A kérdések átlagpontszáma:{average:.1f}")

average_points()
