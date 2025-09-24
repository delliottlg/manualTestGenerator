# Manual Test Generator for qTest

A Python tool to generate qTest-compatible Excel (.xls) files for manual test case imports.

## Purpose
This tool helps QA engineers create properly formatted Excel files that can be imported directly into qTest without column mapping issues.

## Installation

### Prerequisites
- Python 3.x
- Required packages:
```bash
pip install xlwt
```

## Quick Start

1. Clone this repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the generator: `python generate_qtest_excel.py`
4. Import the generated .xls file into qTest

## qTest Column Requirements

The following columns are required for successful qTest import:

| Column Header | Description | Valid Values | Notes |
|--------------|-------------|--------------|-------|
| Test Case ID | Unique test identifier | Leave blank | qTest auto-assigns |
| Test Case Name | Name of the test | Any text | Required |
| Description | Test case description | Any text | Optional |
| Precondition | Prerequisites for test | Any text | Optional |
| Priority | Test priority level | Low/Medium/High | Required |
| Type | Test type | Manual | Must be "Manual" |
| Status | Test case status | New/In Progress/Ready For Baseline/Baselined | Required |
| Test Step # | Step number | 1, 2, 3, etc. | Required for steps |
| Test Step Description | What to do in this step | Any text | Required for steps |
| Test Data | Test data for the step | Any text | **NOT IMPORTED - Don't use** |
| Expected Result | Expected outcome | Any text | Required for steps |

## Important Notes

### What NOT to Do
1. **Don't guess system values** - Leave Test Case ID blank
2. **Don't use Test Data column** - This column is not imported by qTest. Put all test data in the Test Step Description
3. **Don't use invalid enum values** - Status and Type must use exact values from the list above

### Best Practices
1. Include all test data directly in the Test Step Description
2. Keep step descriptions clear and actionable
3. Make expected results specific and verifiable
4. Use consistent formatting across all test cases

## Example Usage

```python
from qtest_generator import QTestGenerator

# Create a new test case
generator = QTestGenerator()
generator.create_test_case(
    name="Login Test",
    description="Verify user can login",
    priority="High",
    steps=[
        ("Navigate to login page", "Login page is displayed"),
        ("Enter username and password", "Credentials are entered"),
        ("Click login button", "User is logged in successfully")
    ]
)
generator.save("login_test.xls")
```

## Project Structure
```
manualTestGenerator/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── generate_qtest_excel.py   # Main generator script
├── qtest_generator.py        # Core library
├── templates/               # Example templates
│   └── basic_template.json
└── examples/                # Example test cases
    └── sample_test.xls
```

## Troubleshooting

### Common Import Errors

1. **"Invalid test case id"**
   - Solution: Leave Test Case ID column blank

2. **"Status must be among..."**
   - Solution: Use only: New, In Progress, Ready For Baseline, or Baselined

3. **"Type must be Manual"**
   - Solution: Always set Type column to "Manual" (not "Functional" or others)

4. **Missing test data**
   - Solution: Don't use Test Data column - include data in Test Step Description

## License
MIT