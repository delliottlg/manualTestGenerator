#!/usr/bin/env python3
"""
Main script to generate qTest-compatible Excel files
"""

import sys
from qtest_generator import QTestGenerator


def main():
    """Main entry point for the generator"""
    print("=" * 60)
    print("qTest Excel Generator")
    print("=" * 60)
    print()

    # Get test case details from user
    test_name = input("Enter test case name: ").strip()
    if not test_name:
        print("Error: Test case name is required")
        sys.exit(1)

    description = input("Enter test case description (optional): ").strip()
    precondition = input("Enter preconditions (optional): ").strip()

    # Get priority
    print("\nSelect priority:")
    print("1. Low")
    print("2. Medium (default)")
    print("3. High")
    priority_choice = input("Enter choice (1-3): ").strip() or "2"
    priority_map = {"1": "Low", "2": "Medium", "3": "High"}
    priority = priority_map.get(priority_choice, "Medium")

    # Get status
    print("\nSelect status:")
    print("1. New (default)")
    print("2. In Progress")
    print("3. Ready For Baseline")
    print("4. Baselined")
    status_choice = input("Enter choice (1-4): ").strip() or "1"
    status_map = {
        "1": "New",
        "2": "In Progress",
        "3": "Ready For Baseline",
        "4": "Baselined"
    }
    status = status_map.get(status_choice, "New")

    # Get test steps
    print("\nEnter test steps (press Enter twice to finish):")
    steps = []
    step_num = 1
    while True:
        print(f"\n--- Step {step_num} ---")
        step_desc = input("Step description (or press Enter to finish): ").strip()
        if not step_desc:
            break

        expected = input("Expected result: ").strip()
        if not expected:
            print("Warning: Expected result is required for each step")
            expected = input("Expected result: ").strip()

        steps.append((step_desc, expected))
        step_num += 1

    # Generate the Excel file
    print("\n" + "=" * 60)
    print("Generating Excel file...")

    generator = QTestGenerator()
    generator.add_test_case(
        name=test_name,
        description=description,
        precondition=precondition,
        priority=priority,
        status=status,
        steps=steps
    )

    # Save the file
    filename = input("\nEnter filename (or press Enter for auto-generated): ").strip()
    saved_file = generator.save(filename if filename else None)

    print(f"\n✓ Test case saved to: {saved_file}")
    print("\nYou can now import this file into qTest.")
    print("\nRemember:")
    print("- Test Case ID will be auto-assigned by qTest")
    print("- Test Data column is not imported (include data in step descriptions)")
    print("- Type is set to 'Manual' (required for import)")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
        sys.exit(0)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)