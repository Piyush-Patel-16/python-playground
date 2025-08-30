import sys
from decimal import Decimal

ideal_temp=95.5
current_temp=95.49999999999999999999999999999999999999999999999999999999999999999

print(f"ideal temp: {ideal_temp}")
print(f"current temp: {current_temp}")
print(f"differene in temps:{ideal_temp-current_temp}")

print(sys.float_info)
