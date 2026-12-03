"""The class that describe the staff of a construction company."""


class Employee:
    """Employee:person working for the company. Has a name and no contract."""

    title = "employee"

    def __init__(self, name):
        """Add an employee after checking that the name is strictly a str."""
        if not isinstance(name, str):
            raise TypeError("name must be a string")
        self.__name = name

    @property
    def name(self):
        """Give the name of the employee, which can not be changed."""
        return self.__name

    def monthly_pay(self):
        """Do not give out pay if a contract is absent."""
        raise NotImplementedError("monthly_pay() is not implemented")

    def check_amount(self, label, value):
        """Check that an amount is a positive integer, no booleans."""
        if type(value) is not int:
            raise TypeError(f"{label} must be an integer")
        if value <= 0:
            raise ValueError(f"{label} must be greater than 0")

    def __str__(self):
        """Introduce the employee: the name of its class, then its name."""
        return f"[{type(self).__name__}] {self.name}"


class Engineer(Employee):
    """An engineer inherits employees name and is paid yearly"""

    title = "engineer"

    def __init__(self, name, salary):
        """An Engineer: parent checks name and salary"""
        super().__init__(name)
        self.check_amount("salary", salary)
        self.__salary = salary

    @property
    def salary(self):
        """The immutable yearly salary of an engineer"""
        return self.__salary

    def monthly_pay(self):
        """returns a twelfth of the yearly salary, rounded to a whole number"""
        return self.salary // 12


class SeniorEngineer(Engineer):
    """An engineer with a seniority bonus"""

    title = "senior engineer"

    def monthly_pay(self):
        """A senior engineer is paid like an engineer plus 500 a month"""
        return super().monthly_pay() + 500


class Mentor:
    """A mentor is anyone with hours set aside each month for mentoring."""

    def __init__(self, hours=10):
        """Create a mentor whose hours are checked by the hours property."""
        self.hours = hours

    @property
    def hours(self):
        """Return the mentoring hours left this month."""
        return self.__hours

    @hours.setter
    def hours(self, value):
        """Check the hours are an integer, not negative, and store them."""
        if type(value) is not int:
            raise TypeError("hours must be an integer")
        if value < 0:
            raise ValueError("hours must not be negative")
        self.__hours = value

    def book_session(self):
        """Book a session of 2 hours, if the mentor has that much left."""
        if self.hours < 2:
            raise ValueError("no mentoring hours left")
        self.hours = self.hours - 2


class TechLead(Mentor, SeniorEngineer):
    """A tech lead is a senior engineer who also mentors other people."""

    title = "tech lead"

    def __init__(self, name, salary, hours=10):
        """Create a tech lead: hired as a senior engineer, then as a mentor."""
        SeniorEngineer.__init__(self, name, salary)
        Mentor.__init__(self, hours)

    def __str__(self):
        """Introduce the tech lead like an employee, then give its hours."""
        return f"{super().__str__()} ({self.hours} hours)"


class Team(list):
    """A team is a list of employees who work together."""

    def payroll(self):
        """Return the sum of the monthly pays of the team, 0 when empty."""
        return sum(employee.monthly_pay() for employee in self)

    def print_by_pay(self):
        """Print the employees, the highest monthly pay first."""
        ranked = sorted(self, key=lambda e: e.monthly_pay(), reverse=True)
        for employee in ranked:
            print(employee)

    def append(self, employee):
        """Add an employee to the team, if it is one and there is room."""
        if not isinstance(employee, Employee):
            raise TypeError("only employees join a team")
        if len(self) >= 4:
            raise ValueError("the team is full")
        super().append(employee)
