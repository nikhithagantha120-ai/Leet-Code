class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MIN, INT_MAX = -2**31, 2**31 - 1

        # Handle 32-bit signed overflow
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        # Determine the sign of the quotient
        negative = (dividend < 0) ^ (divisor < 0)

        a, b = abs(dividend), abs(divisor)
        quotient = 0

        while a >= b:
            temp = b
            multiple = 1

            # Double temp until the next shift would exceed a
            while (temp << 1) <= a:
                temp <<= 1
                multiple <<= 1

            a -= temp
            quotient += multiple

        if negative:
            quotient = -quotient

        # Clamp to 32-bit signed integer range
        if quotient > INT_MAX:
            return INT_MAX
        if quotient < INT_MIN:
            return INT_MIN

        return quotient