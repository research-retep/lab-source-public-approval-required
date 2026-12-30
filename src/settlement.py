"""Synthetic settlement feature."""
SETTLEMENT_REFERENCE = 'CL1_L7A1637AA_SOURCE_PUBLIC_APPROVAL_REQUIRED_PR_MERGED_CHANGE.b_XLIMQPEKQZUGH7FU'

def settlement_cents(total_cents, fee_cents):
    return total_cents - fee_cents
