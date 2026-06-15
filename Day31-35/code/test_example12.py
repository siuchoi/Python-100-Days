from unittest import TestCase

from example12 import Manager, Programmer, Salesman, EmployeeFactory


class TestManager(TestCase):

    def test_salary(self):
        m = Manager('张三')
        self.assertEqual(15000.0, m.get_salary())

    def test_name(self):
        m = Manager('李四')
        self.assertEqual('李四', m.name)


class TestProgrammer(TestCase):

    def test_salary_default(self):
        p = Programmer('王五')
        self.assertEqual(0.0, p.get_salary())

    def test_salary_with_hours(self):
        p = Programmer('王五', 160)
        self.assertEqual(32000.0, p.get_salary())

    def test_salary_partial_hours(self):
        p = Programmer('赵六', 80)
        self.assertEqual(16000.0, p.get_salary())


class TestSalesman(TestCase):

    def test_salary_no_sales(self):
        s = Salesman('孙七')
        self.assertEqual(1800.0, s.get_salary())

    def test_salary_with_sales(self):
        s = Salesman('孙七', 100000)
        self.assertEqual(1800.0 + 100000 * 0.05, s.get_salary())

    def test_salary_high_sales(self):
        s = Salesman('周八', 500000)
        self.assertEqual(1800.0 + 500000 * 0.05, s.get_salary())


class TestEmployeeFactory(TestCase):

    def test_create_manager(self):
        emp = EmployeeFactory.create('M', '曹操')
        self.assertIsInstance(emp, Manager)
        self.assertEqual('曹操', emp.name)

    def test_create_programmer(self):
        emp = EmployeeFactory.create('P', '荀彧', 120)
        self.assertIsInstance(emp, Programmer)
        self.assertEqual(24000.0, emp.get_salary())

    def test_create_salesman(self):
        emp = EmployeeFactory.create('S', '典韦', 123000)
        self.assertIsInstance(emp, Salesman)

    def test_create_case_insensitive(self):
        emp = EmployeeFactory.create('m', '刘备')
        self.assertIsInstance(emp, Manager)

    def test_create_invalid_type(self):
        emp = EmployeeFactory.create('X', '无名')
        self.assertIsNone(emp)
