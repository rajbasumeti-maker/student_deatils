from student import student_details

from student import student_details
def test_student_details():
    return student_details("basu", "01fe25bca003", "abc college", "hubli")
expected = "Student Name: basu\nUSN: 01fe25bca003\nCollege: abc college\nCity: hubli"
assert test_student_details() == expected 