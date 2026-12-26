
# HarvestIQ - Design Document

## Project Overview
HarvestIQ is a Data Science and Analytics project
for Yamuna Cold Storage and Agro Pvt. Ltd.

The goal is to evaluate whether purchasing and
storing potatoes was profitable.

## Data Flow

### Input Files
- Twelve monthly purchase and sales ledger files.
- Agmarknet Agra mandi price data.

### Cleaning Steps
- Inspect all input files.
- Handle missing and duplicate records.
- Standardize dates and numeric values.
- Validate potato size categories.
- Check data consistency.

### Output Tables
- Purchase Records
- Sales Records
- Mandi Prices
- Storage and Weight Loss
- Profit and Loss Summary

## Key Measures
- Purchase Cost
- Sales Revenue
- Monthly Weight Loss
- Storage Cost: Rs. 28 per bag per month
- Mandi Price Comparison
- Net Profit or Loss

## Validation Checks
- Missing values
- Duplicate records
- Invalid dates
- Invalid quantities and prices

## Client Approval
Status: Pending

## Open Points
- Verify all 12 monthly ledger files and their formats.
- Confirm the exact date range for Agra mandi data.
- Verify Rule 4 before implementing weight-loss calculations.
- Identify and flag unclear ledger entries.

## Working Assumptions
- Ledger quantities will be interpreted in bags.
- Storage costs will follow the confirmed monthly rate.
- Only ledger-recorded additional expenses will be included.
- Unclear values will be preserved and flagged for review.
- Assumptions will be revised if source data contradicts them.

## Client Approval
Status: Pending client review.
Reviewer: Rakesh Agarwal.
Updated design document to be resubmitted for approval.
