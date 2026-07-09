# Sentinel_Suite
Known limitation — leetspeak vs. numeric context
The current normalize_pattern() implementation only protects trailing digit blocks (digits at the very end of the password) from leetspeak reversal. It correctly distinguishes a real number like the 2024 in Password2024 from a leetspeak substitution like the 0 in P@ssw0rd, but only when that number sits at the end of the string.
This means:

✅ Handles correctly: Password2024, Summer99, M1ke_1990 (number/year at the end)
❌ Does not handle correctly: 2024Password (number at the start) or Pass2024word (number in the middle) — in these cases, leetspeak reversal will still incorrectly convert digits like 0, 1, 4, 7 inside that number block into letters, breaking the digit-collapsing step.