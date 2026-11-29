import csv


def generate_marks_report(records):
    with open("marks.csv", "w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["name", "marks"])
        for name, marks in records:
            writer.writerow([name, marks])
    with open("marks.csv", newline="") as csv_file:
        reader = csv.reader(csv_file)
        next(reader)
        rows = [(row[0], int(row[1])) for row in reader]
    total = sum(marks for _, marks in rows)
    average = total / len(rows)
    topper_name, topper_marks = rows[0]
    for name, marks in rows:
        if marks > topper_marks:
            topper_name, topper_marks = name, marks
    above_sixty = sum(1 for _, marks in rows if marks >= 60)
    print(f"Class Average: {average:.2f}")
    print(f"Topper: {topper_name} {topper_marks}")
    print(f"Above or Equal 60: {above_sixty}")
