from loan import LoanProcessingSystem


def check(test_name, condition):
    if condition:
        print(test_name + ": PASS")
    else:
        print(test_name + ": FAIL")


def create_loan(age=30, salary=50000, existing_loan=100000,
                credit_score=750, employment_type="Salaried",
                requested_loan=1000000, tenure=10):

    return LoanProcessingSystem(
        "C001",
        age,
        salary,
        existing_loan,
        credit_score,
        employment_type,
        requested_loan,
        tenure
    )


print("===== LOAN PROCESSING QA TEST =====")
print()


# Minimum age
loan = create_loan(age=21)
valid, message = loan.validate()
check("TC01 Minimum Age", valid)


# Age below minimum
loan = create_loan(age=20)
valid, message = loan.validate()
check("TC02 Age Below Minimum", not valid)


# Maximum age
loan = create_loan(age=60)
valid, message = loan.validate()
check("TC03 Maximum Age", valid)


# Age above maximum
loan = create_loan(age=61)
valid, message = loan.validate()
check("TC04 Age Above Maximum", not valid)


# Invalid salary
loan = create_loan(salary=-5000)
valid, message = loan.validate()
check("TC05 Invalid Salary", not valid)


# Zero salary
try:
    loan = create_loan(salary=0)
    loan.calculate_dti()
    check("TC06 Zero Salary", False)
except ValueError:
    check("TC06 Zero Salary", True)


# Poor credit score
loan = create_loan(credit_score=600)
valid, message = loan.validate()
check("TC07 Poor Credit Score", not valid)


# Existing loan exceeds threshold
loan = create_loan(existing_loan=2000001)
valid, message = loan.validate()
check("TC08 Existing Loan Threshold", not valid)


# High DTI
loan = create_loan(
    salary=20000,
    existing_loan=1000000
)
valid, message = loan.validate()
check("TC09 High DTI", not valid)


# Salaried
loan = create_loan(employment_type="Salaried")
valid, message = loan.validate()
check("TC10 Salaried Employment", valid)


# Self-employed
loan = create_loan(employment_type="Self-Employed")
valid, message = loan.validate()
check("TC11 Self-Employed", valid)


# Government
loan = create_loan(employment_type="Government")
valid, message = loan.validate()
check("TC12 Government Employment", valid)


# Invalid employment
loan = create_loan(employment_type="Unemployed")
valid, message = loan.validate()
check("TC13 Invalid Employment", not valid)


# Minimum loan
loan = create_loan(requested_loan=50000)
valid, message = loan.validate()
check("TC14 Minimum Loan Amount", valid)


# Below minimum loan
loan = create_loan(requested_loan=49999)
valid, message = loan.validate()
check("TC15 Below Minimum Loan", not valid)


# Maximum loan
loan = create_loan(
    salary=100000,
    existing_loan=100000,
    requested_loan=5000000
)
valid, message = loan.validate()
check("TC16 Maximum Loan Amount", valid)


# Above maximum loan
loan = create_loan(requested_loan=5000001)
valid, message = loan.validate()
check("TC17 Above Maximum Loan", not valid)


# EMI accuracy
loan = create_loan(
    requested_loan=1000000,
    credit_score=750,
    tenure=10
)

actual_emi = loan.calculate_emi()
expected_emi = 12132.08

check(
    "TC18 EMI Calculation",
    abs(actual_emi - expected_emi) < 1
)


# Invalid tenure
loan = create_loan(tenure=0)
valid, message = loan.validate()
check("TC19 Invalid Tenure", not valid)


# Loan exceeds eligible amount
loan = create_loan(
    salary=30000,
    credit_score=650,
    requested_loan=3000000
)
valid, message = loan.validate()
check("TC20 Loan Above Eligible Amount", not valid)


# Negative existing loan
loan = create_loan(existing_loan=-1000)
valid, message = loan.validate()
check("TC21 Negative Existing Loan", not valid)


# Exception handling
try:
    loan = create_loan(salary=0)
    loan.calculate_dti()
    check("TC22 Exception Handling", False)
except ValueError:
    check("TC22 Exception Handling", True)


print()
print("===== QA TESTING COMPLETED =====")
