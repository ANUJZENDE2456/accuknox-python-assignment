
import requests
import matplotlib.pyplot as plt


# Step 1: Fetch student scores from API
def fetch_students():
    url = "http://127.0.0.1:5001/api/students"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        print("API Error:", e)
        return []


# Step 2: Calculate average marks
def calculate_averages(students):
    results = []

    for student in students:
        scores = student.get("scores", [])

        if not scores:
            continue

        average = sum(scores) / len(scores)

        results.append({
            "name": student["name"],
            "average": average
        })

    return results


# Step 3: Display student averages
def display_results(results):
    print("\nSTUDENT TEST SCORE REPORT")
    print("-" * 50)

    for student in results:
        print(
            f"Student: {student['name']} | "
            f"Average: {student['average']:.2f}"
        )


# Step 4: Generate bar chart
def generate_chart(results):
    names = [student["name"] for student in results]
    averages = [student["average"] for student in results]

    plt.figure(figsize=(9, 5))

    plt.bar(names, averages)

    plt.title("Average Test Scores by Student")
    plt.xlabel("Student Names")
    plt.ylabel("Average Marks")

    plt.ylim(0, 100)

    for i, average in enumerate(averages):
        plt.text(i, average + 1, f"{average:.1f}", ha="center")

    plt.tight_layout()

    plt.savefig("student_scores_chart.png")

    print("\nChart saved as student_scores_chart.png")

    plt.show()


# Main execution
def main():
    students = fetch_students()

    if not students:
        print("No student data retrieved.")
        return

    results = calculate_averages(students)

    if not results:
        print("No valid student scores found.")
        return

    display_results(results)
    generate_chart(results)


if __name__ == "__main__":
    main()
