# qTest Import Guide - Lessons Learned

## Critical Rules for qTest Excel Import

### 1. Column Headers Must Be Exact
qTest requires specific column headers. They are case-sensitive:
- ✅ `Test Case Name`
- ❌ `Test Name` or `test case name`

### 2. Don't Guess System Values
**Test Case ID**: Leave blank - qTest will auto-assign
- ✅ Leave empty
- ❌ Don't use: SGD-5115, TC-001, etc.

### 3. Use Valid Enum Values Only

**Type** (must be exactly one of):
- ✅ Manual
- ❌ Functional, Automated, Integration, etc.

**Status** (must be exactly one of):
- ✅ New
- ✅ In Progress
- ✅ Ready For Baseline
- ✅ Baselined
- ❌ Ready, Draft, Active, etc.

**Priority** (must be exactly one of):
- ✅ Low
- ✅ Medium
- ✅ High
- ❌ Critical, P1, Urgent, etc.

### 4. Test Data Column Is NOT Imported
qTest ignores the Test Data column completely.

**Solution**: Include all test data directly in the Test Step Description

❌ Wrong way:
```
Step Description: "Enter credentials"
Test Data: "username: test@example.com, password: Test123!"
```

✅ Right way:
```
Step Description: "Enter credentials - username: test@example.com, password: Test123!"
Test Data: "" (leave empty)
```

## Complete Column Reference

| Column | Required | Valid Values | Notes |
|--------|----------|--------------|-------|
| Test Case ID | No | Leave blank | Auto-assigned by qTest |
| Test Case Name | Yes | Any text | Main identifier |
| Description | No | Any text | Test overview |
| Precondition | No | Any text | Prerequisites |
| Priority | Yes | Low/Medium/High | Exact values only |
| Type | Yes | Manual | Must be "Manual" |
| Status | Yes | New/In Progress/Ready For Baseline/Baselined | Exact values only |
| Test Step # | Yes* | 1, 2, 3... | *For step rows |
| Test Step Description | Yes* | Any text | *For step rows |
| Test Data | No | Not imported | Don't use |
| Expected Result | Yes* | Any text | *For step rows |

## Excel File Structure

### Row 1: Headers
```
Test Case ID | Test Case Name | Description | ... | Expected Result
```

### Row 2: Test Case Info
```
(empty) | "Login Test" | "Verify login" | ... | (empty for non-step rows)
```

### Row 3+: Test Steps
```
(empty) | (empty) | (empty) | ... | "1" | "Navigate to login" | (empty) | "Login page shown"
```

## Common Import Errors and Solutions

| Error Message | Cause | Solution |
|--------------|-------|----------|
| "Invalid test case id" | Used custom ID | Leave Test Case ID blank |
| "Status must be among..." | Invalid status value | Use exact values: New, In Progress, etc. |
| "Type must be Manual" | Wrong test type | Always use "Manual" |
| "Missing required field" | Empty required column | Check Test Case Name, Priority, Type, Status |
| "Test data not showing" | Used Test Data column | Move data to Test Step Description |

## Pre-Import Checklist

- [ ] Test Case ID column is empty
- [ ] Type column contains "Manual"
- [ ] Status uses valid values (New/In Progress/Ready For Baseline/Baselined)
- [ ] Priority uses valid values (Low/Medium/High)
- [ ] No data in Test Data column
- [ ] All test data included in Test Step Description
- [ ] Test steps are numbered sequentially
- [ ] Each step has Expected Result

## Tips for Success

1. **Start Simple**: Test with one simple test case first
2. **Validate Locally**: Open in Excel to verify structure before import
3. **Check Encoding**: Save as .xls (not .xlsx) for compatibility
4. **Batch Wisely**: Import similar test cases together
5. **Document Issues**: Keep notes on any import errors for future reference