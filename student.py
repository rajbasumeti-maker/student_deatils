
import sys
def student_details(name, USN, college, city):
    return f"Student Name: {name}\nUSN: {USN}\nCollege: {college}\nCity: {city}"
if __name__ == "__main__":
    name = sys.argv[1]
    USN = sys.argv[2]
    college = sys.argv[3]
    city = sys.argv[4]
    print(student_details)
    print(student_details(name, USN, college, city))