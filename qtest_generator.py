"""
qTest Excel Generator Library
Generates qTest-compatible Excel files for manual test case imports
"""

import xlwt
from datetime import datetime
from typing import List, Tuple, Optional


class QTestGenerator:
    """Generator for qTest-compatible Excel files"""

    # Valid enum values for qTest
    VALID_PRIORITIES = ['Low', 'Medium', 'High']
    VALID_STATUSES = ['New', 'In Progress', 'Ready For Baseline', 'Baselined']
    VALID_TYPES = ['Manual']  # Only Manual is supported for import

    # Required column headers
    HEADERS = [
        'Test Case ID',
        'Test Case Name',
        'Description',
        'Precondition',
        'Priority',
        'Type',
        'Status',
        'Test Step #',
        'Test Step Description',
        'Test Data',  # Note: This column is NOT imported by qTest
        'Expected Result'
    ]

    def __init__(self):
        """Initialize a new qTest generator"""
        self.workbook = xlwt.Workbook()
        self.worksheet = self.workbook.add_sheet('Test Cases')
        self._write_headers()
        self.current_row = 1

    def _write_headers(self):
        """Write the column headers"""
        for col, header in enumerate(self.HEADERS):
            self.worksheet.write(0, col, header)

    def add_test_case(self,
                       name: str,
                       description: str = '',
                       precondition: str = '',
                       priority: str = 'Medium',
                       status: str = 'New',
                       steps: Optional[List[Tuple[str, str]]] = None):
        """
        Add a test case to the Excel file

        Args:
            name: Test case name
            description: Test case description
            precondition: Prerequisites for the test
            priority: Test priority (Low/Medium/High)
            status: Test status (New/In Progress/Ready For Baseline/Baselined)
            steps: List of tuples (step_description, expected_result)

        Raises:
            ValueError: If invalid priority or status values are provided
        """
        # Validate inputs
        if priority not in self.VALID_PRIORITIES:
            raise ValueError(f"Priority must be one of: {', '.join(self.VALID_PRIORITIES)}")
        if status not in self.VALID_STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(self.VALID_STATUSES)}")

        # Write test case info row
        test_data = [
            '',  # Test Case ID - leave blank for qTest to assign
            name,
            description,
            precondition,
            priority,
            'Manual',  # Type must always be Manual
            status,
            '',  # Test Step # - empty for header row
            '',  # Test Step Description
            '',  # Test Data - NOT IMPORTED, leave empty
            ''   # Expected Result
        ]

        for col, value in enumerate(test_data):
            self.worksheet.write(self.current_row, col, value)
        self.current_row += 1

        # Write test steps if provided
        if steps:
            for step_num, (step_desc, expected) in enumerate(steps, 1):
                self._add_test_step(step_num, step_desc, expected)

    def _add_test_step(self, step_number: int, description: str, expected_result: str):
        """
        Add a test step to the current test case

        Args:
            step_number: Step number (1, 2, 3, etc.)
            description: What to do in this step (include any test data here)
            expected_result: Expected outcome
        """
        step_data = [
            '',  # Test Case ID
            '',  # Test Case Name
            '',  # Description
            '',  # Precondition
            '',  # Priority
            '',  # Type
            '',  # Status
            str(step_number),  # Test Step #
            description,  # Test Step Description (include test data here)
            '',  # Test Data - DO NOT USE, not imported by qTest
            expected_result  # Expected Result
        ]

        for col, value in enumerate(step_data):
            self.worksheet.write(self.current_row, col, value)
        self.current_row += 1

    def save(self, filename: str = None):
        """
        Save the Excel file

        Args:
            filename: Output filename (defaults to timestamp-based name)

        Returns:
            str: The filename that was saved
        """
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'qtest_import_{timestamp}.xls'

        # Ensure .xls extension
        if not filename.endswith('.xls'):
            filename += '.xls'

        self.workbook.save(filename)
        return filename

    def add_blank_row(self):
        """Add a blank row between test cases for readability"""
        self.current_row += 1


# Example usage
if __name__ == "__main__":
    # Create a sample test case
    generator = QTestGenerator()

    # Add a test case
    generator.add_test_case(
        name="User Login Test",
        description="Verify that users can successfully log into the application",
        precondition="Application is installed and accessible",
        priority="High",
        status="New",
        steps=[
            ("Navigate to the login page", "Login page is displayed with username and password fields"),
            ("Enter valid username: testuser@example.com", "Username is entered in the field"),
            ("Enter valid password: ********", "Password is entered and masked"),
            ("Click the Login button", "User is successfully logged in and redirected to dashboard"),
            ("Verify user dashboard displays correct username", "Dashboard shows 'Welcome, testuser'")
        ]
    )

    # Save the file
    saved_file = generator.save("example_test_case.xls")
    print(f"Test case saved to: {saved_file}")