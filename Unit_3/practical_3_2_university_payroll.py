# Name: Aditya Pratap Singh
# Roll Number: RU-25-10105
# Unit: Unit 3
# Question Number: 3.2

"""University Employee & Payroll System using inheritance, overriding, and polymorphism."""


class Employee:
    """Base university employee class."""

    def __init__(self, emp_id: str, name: str, department: str, base_salary: float) -> None:
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self) -> float:
        """Compute monthly salary for the employee."""
        return self.base_salary

    def display_info(self) -> str:
        """Return formatted employee and monthly pay summary."""
        return (
            f"[{self.emp_id}] {self.name:<18} | Dept: {self.department:<14} | "
            f"Role: {'Base':<11} | Pay: INR {self.calculate_salary():>10.2f}"
        )


class FullTimeEmployee(Employee):
    """Full-time faculty/staff receiving HRA, DA, and performance bonus."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        base_salary: float,
        hra_rate: float = 0.20,
        da_rate: float = 0.15,
        bonus: float = 5000.0,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary)
        self.hra_rate = hra_rate
        self.da_rate = da_rate
        self.bonus = float(bonus)

    def calculate_salary(self) -> float:
        hra = self.base_salary * self.hra_rate
        da = self.base_salary * self.da_rate
        return round(self.base_salary + hra + da + self.bonus, 2)

    def display_info(self) -> str:
        return (
            f"[{self.emp_id}] {self.name:<18} | Dept: {self.department:<14} | "
            f"Role: {'Full-Time':<11} | Pay: INR {self.calculate_salary():>10.2f} "
            f"(Base {self.base_salary:.0f} + HRA/DA + Bonus {self.bonus:.0f})"
        )


class PartTimeEmployee(Employee):
    """Part-time lecturer/staff paid by hourly rate multiplied by hours worked."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        hourly_rate: float,
        hours_worked: float,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary=0.0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self) -> float:
        return round(self.hourly_rate * self.hours_worked, 2)

    def display_info(self) -> str:
        return (
            f"[{self.emp_id}] {self.name:<18} | Dept: {self.department:<14} | "
            f"Role: {'Part-Time':<11} | Pay: INR {self.calculate_salary():>10.2f} "
            f"({self.hours_worked:.1f} hrs @ INR {self.hourly_rate:.0f}/hr)"
        )


class Intern(Employee):
    """University intern paid a fixed stipend scaled by attendance factor."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        stipend: float,
        attendance_factor: float,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary=stipend)
        if not (0.0 <= attendance_factor <= 1.0):
            raise ValueError("Attendance factor must be between 0.0 and 1.0.")
        self.attendance_factor = float(attendance_factor)

    def calculate_salary(self) -> float:
        return round(self.base_salary * self.attendance_factor, 2)

    def display_info(self) -> str:
        return (
            f"[{self.emp_id}] {self.name:<18} | Dept: {self.department:<14} | "
            f"Role: {'Intern':<11} | Pay: INR {self.calculate_salary():>10.2f} "
            f"(Stipend {self.base_salary:.0f} x {self.attendance_factor:.2f} attendance)"
        )


def generate_payroll_report(employees: list[Employee]) -> None:
    """Iterate polymorphically over mixed Employee objects to build a payroll report."""
    print("=" * 98)
    print("                      UNIVERSITY MONTHLY PAYROLL REPORT")
    print("=" * 98)

    total_expenditure = 0.0
    department_totals: dict[str, float] = {}

    for emp in employees:
        salary = emp.calculate_salary()
        total_expenditure += salary
        department_totals[emp.department] = department_totals.get(emp.department, 0.0) + salary
        print(emp.display_info())

    print("-" * 98)
    print("Department-wise Expenditure:")
    for dept, amount in sorted(department_totals.items()):
        print(f"  - {dept:<18}: INR {amount:>10.2f}")
    print("-" * 98)
    print(f"Total Employees          : {len(employees)}")
    print(f"Total Monthly Expenditure: INR {total_expenditure:,.2f}")
    print("=" * 98)


def main() -> None:
    """Create mixed university employee instances and generate the payroll report."""
    staff: list[Employee] = [
        FullTimeEmployee("EMP101", "Dr. Meera Nair", "Computer Sci", 65000.0, bonus=8000.0),
        FullTimeEmployee("EMP102", "Prof. Raj Verma", "Mathematics", 58000.0, bonus=5000.0),
        PartTimeEmployee("EMP201", "Anita Deshmukh", "Computer Sci", hourly_rate=950.0, hours_worked=36),
        PartTimeEmployee("EMP202", "Karan Kulkarni", "Physics", hourly_rate=850.0, hours_worked=28),
        Intern("EMP301", "Rohan Sharma", "Computer Sci", stipend=18000.0, attendance_factor=0.95),
        Intern("EMP302", "Priya Iyer", "Data Science", stipend=20000.0, attendance_factor=0.88),
    ]
    generate_payroll_report(staff)


if __name__ == "__main__":
    main()
