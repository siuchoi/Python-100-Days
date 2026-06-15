from unittest import TestCase

from example16 import Student, School


class TestStudent(TestCase):

    def test_init(self):
        s = Student(1001, '王大锤')
        self.assertEqual(1001, s.stuid)
        self.assertEqual('王大锤', s.name)

    def test_str(self):
        s = Student(1001, '王大锤')
        self.assertEqual('1001: 王大锤', str(s))

    def test_repr(self):
        s = Student(1001, '王大锤')
        self.assertEqual('1001: 王大锤', repr(s))

    def test_hash_equal(self):
        s1 = Student(1001, '王大锤')
        s2 = Student(1001, '王大锤')
        self.assertEqual(hash(s1), hash(s2))
        self.assertEqual(s1, s2)

    def test_hash_not_equal(self):
        s1 = Student(1001, '王大锤')
        s2 = Student(1001, '白元芳')
        self.assertNotEqual(s1, s2)

    def test_in_set(self):
        students = set()
        students.add(Student(1001, '王大锤'))
        students.add(Student(1001, '王大锤'))
        students.add(Student(1001, '白元芳'))
        self.assertEqual(2, len(students))

    def test_slots(self):
        s = Student(1001, '王大锤')
        s.gender = 'Male'
        self.assertEqual('Male', s.gender)
        with self.assertRaises(AttributeError):
            s.birth = '2000-01-01'


class TestSchool(TestCase):

    def test_setitem_getitem(self):
        school = School('千锋教育')
        school[1001] = Student(1001, '王大锤')
        school[1002] = Student(1002, '白元芳')
        self.assertEqual('王大锤', school[1001].name)
        self.assertEqual('白元芳', school[1002].name)

    def test_name(self):
        school = School('千锋教育')
        self.assertEqual('千锋教育', school.name)

    def test_missing_key(self):
        school = School('测试学校')
        with self.assertRaises(KeyError):
            _ = school[9999]
