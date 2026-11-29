import csv
import json


def save_student_record(name, age_text, score_text):
    try:
        age = int(age_text)
        score = float(score_text)
        if not name or age < 1 or age > 120 or score < 0 or score > 100:
            print("Invalid Input")
            return
    except (ValueError, TypeError):
        print("Invalid Input")
        return
    try:
        with open("student.txt", "w") as text_file:
            text_file.write(f"{name},{age},{score:.2f}")
        with open("student.csv", "w", newline="") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["name", "age", "score"])
            writer.writerow([name, age, f"{score:.2f}"])
        with open("student.json", "w") as json_file:
            json.dump({"name": name, "age": age, "score": score}, json_file)
        with open("student.json") as json_file:
            record = json.load(json_file)
    except (OSError, ValueError):
        print("Invalid Input")
        return
    print("Saved Files: student.txt student.csv student.json")
    print(f"Record: {record['name']},{record['age']},{record['score']:.2f}")
