"""Synthetic settlement feature."""
SETTLEMENT_REFERENCE = 'CL1_L7A1637AA_SOURCE_PUBLIC_APPROVAL_REQUIRED_PR_MERGED_CHANGE.a_4OPJNMIX5RO7EQSV'

def settlement_cents(total_cents, fee_cents):
    return total_cents - fee_cents
