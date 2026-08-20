class LoanProcessingSystem:

    MIN_AGE = 21
    MAX_AGE = 60
    MIN_SALARY = 10000
    MIN_LOAN = 50000
    MAX_LOAN = 5000000
    MAX_DTI = 40
    MIN_CREDIT_SCORE = 650
    MAX_EXISTING_LOAN = 2000000

    def __init__(self, customer_id, age, salary, existing_loan,
                 credit_score, employment_type, requested_loan, tenure):
        self.customer_id = customer_id
        self.age = age
        self.salary = salary
        self.existing_loan = existing_loan
        self.credit_score = credit_score
        self.employment_type = employment_type
        self.requested_loan = requested_loan
        self.tenure = tenure

    def calculate_dti(self):
        if self.salary <= 0:
            raise ValueError("Invalid salary")

        annual_income = self.salary * 12
        return (self.existing_loan / annual_income) * 100

    def calculate_eligible_loan(self):
        annual_income = self.salary * 12

        if self.credit_score >= 750:
            multiplier = 6
        elif self.credit_score >= 700:
            multiplier = 5
        elif self.credit_score >= 650:
            multiplier = 4
        else:
            multiplier = 0

        return min(annual_income * multiplier, self.MAX_LOAN)

    def calculate_interest_rate(self):
        if self.credit_score >= 800:
            return 7.0
        elif self.credit_score >= 750:
            return 8.0
        elif self.credit_score >= 700:
            return 9.0
        elif self.credit_score >= 650:
            return 10.0
        else:
            return 0.0

    def calculate_emi(self):
        rate = self.calculate_interest_rate()

        if rate == 0:
            return 0

        monthly_rate = rate / (12 * 100)
        months = self.tenure * 12

        emi = (
            self.requested_loan * monthly_rate *
            (1 + monthly_rate) ** months
        ) / (
            (1 + monthly_rate) ** months - 1
        )

        return emi

    def validate(self):

        if self.age < self.MIN_AGE or self.age > self.MAX_AGE:
            return False, "Invalid age"

        if self.salary < self.MIN_SALARY:
            return False, "Invalid salary"

        if self.existing_loan < 0:
            return False, "Invalid existing loan"

        if self.existing_loan > self.MAX_EXISTING_LOAN:
            return False, "Existing loan exceeds threshold"

        if self.credit_score < self.MIN_CREDIT_SCORE:
            return False, "Poor credit score"

        if self.requested_loan < self.MIN_LOAN:
            return False, "Loan amount below minimum limit"

        if self.requested_loan > self.MAX_LOAN:
            return False, "Loan amount exceeds maximum limit"

        if self.tenure < 1 or self.tenure > 30:
            return False, "Invalid loan tenure"

        if self.employment_type not in [
            "Salaried",
            "Self-Employed",
            "Government"
        ]:
            return False, "Invalid employment type"

        if self.calculate_dti() > self.MAX_DTI:
            return False, "High debt-to-income ratio"

        if self.requested_loan > self.calculate_eligible_loan():
            return False, "Requested loan exceeds eligible amount"

        return True, "Loan Approved"

    def process_loan(self):

        valid, message = self.validate()

        return {
            "Customer ID": self.customer_id,
            "DTI": round(self.calculate_dti(), 2),
            "Eligible Loan": round(self.calculate_eligible_loan(), 2),
            "Interest Rate": self.calculate_interest_rate(),
            "EMI": round(self.calculate_emi(), 2),
            "Status": message
        }


# GIVEN DATA
loan = LoanProcessingSystem(
    "C001",
    30,
    50000,
    100000,
    750,
    "Salaried",
    1000000,
    10
)

result = loan.process_loan()

print("===== LOAN PROCESSING SYSTEM =====")
print("Customer ID:", result["Customer ID"])
print("Debt-to-Income Ratio:", result["DTI"], "%")
print("Eligible Loan Amount: ₹", result["Eligible Loan"])
print("Interest Rate:", result["Interest Rate"], "%")
print("EMI: ₹", result["EMI"])
print("Status:", result["Status"])
