#STUDENT MARKS FILE PROCESSOR

def process_marks():
    total = 0
    count = 0
    invalid = 0

    try:
        file = open("marks.txt", "r")
        lines = file.readlines()

        if not lines:
            raise Exception("File is empty.")

        for line in lines:
            try:
                name, marks = line.strip().split(",")
                marks = float(marks)

                print("Name:", name, "Marks:", marks)

                total += marks
                count += 1

            except ValueError:
                print("Invalid record skipped:", line.strip())
                invalid += 1

        if count > 0:
            average = total / count
            print("\nAverage Marks:", average)

        print("Valid Records:", count)
        print("Invalid Records:", invalid)

        file.close()

    except FileNotFoundError:
        print("File not found.")

    except Exception as e:
        print("Error:", e)

process_marks()