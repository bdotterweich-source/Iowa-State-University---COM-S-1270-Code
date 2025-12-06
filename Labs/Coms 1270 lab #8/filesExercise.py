#Brooke Dotterweich  Lab #8    11/5/2025



def readStudents(filename1, filename2):
    studentDict = {}
    with open(filename1, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    print(lines)
    student_list = []
    for i in range(1, len(lines)):
        line = lines[i]
        line = line.strip()
        parts = [p.strip() for p in line.split(",")]
        student_list.append(parts)
    
    for student in student_list:
        student_id = student[0]
        student_name = student[1]
        studentDict[student_id] = student_name

    with open(filename2, "r", encoding='utf-8') as f:
        lines = f.readlines()
    
    score_list = []
    for i in range(1, len(lines)):
        line = lines[i]
        line = line.strip()
        parts = [p.strip() for p in line.split(",")]
        score_list.append(parts)
    
    results = {}
    
    for data in score_list:
        student_id = data[0]
        assignment = data[1]
        score = float(data[2])
        print(student_id)
        print(studentDict.keys())

        student_name = studentDict[student_id]

        if student_id in results:
            total_score = results[student_id][1] + 1
            sum_score = results[student_id][2] + score
            average = sum_score / total_score
            results[student_id] = [student_name, total_score, sum_score, average]
        else:
            results[student_id] = [student_name, 1, score, score]
            
    return results


def saveFile(filename, results):
    with open(filename, "w", encoding='utf-8') as f:
        f.write("Student ID,Name,Total Scores,Sum of All Scores,Score Average\n")
        for student_id in results: 
            name, total, sum_score, avg = results[student_id]
            line = f"{student_id},{name},{total},{int(sum_score)},{avg:.1f}\n"
            f.write(line)


def main():
    filename1 = input("what is filename for students? ")
    filename2 = input("What is filename for scores? ")
    contents = readStudents(filename1, filename2)
    saveFile("grades.txt", contents)
    print(contents)


if __name__ == "__main__":
    main()
