from student import student_details

from student import student_details
def test_student_details():
    result = student_details("basu", "01fe25bca003", "abc college", "hubli")
    expected = "Student Name: basu\nUSN: 01fe25bca003\nCollege: abc college\nCity: hubli"
    return result == expected