def test_student_name(student):
    assert student["name"] == "Priya"


def test_student_class(student):
    assert student["class_name"] == "2A"
