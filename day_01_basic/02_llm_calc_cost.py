import sys 

price_input_tokens = float(3/1000000)
price_output_tokens = float(15/1000000)

## Input controls:
    # a. Input range
    # b. input output tokens
    # c. Budget 

budget = float(input("Enter your budget: "))
input_token = float(input("Enter the number of input tokens: "))
output_token = float(input("Enter the number of output tokens: "))

## Calculation rules:

calc_input = input_token * price_input_tokens
calc_output = output_token * price_output_tokens
total_cost = calc_input + calc_output

## escape negative values and budget exceeded

# if any(val < 0.00 for val in (budget, input_token, output_token)):
if budget < 0 or input_token < 0 or output_token < 0:
    print("Invalid Input")
    sys.exit(1)
elif total_cost > budget:
    print("Status: Budget Exceeded")
else:
    print("Status: Within Budget")

print(f"Input cost is ${calc_input:.4f}")
print(f"Output cost is ${calc_output:.4f}")
print(f"The total cost is ${total_cost:.4f}")


## TnC
    # - Hitung input cost dan output cost secara terpisah.
    # - Hitung total cost.
    # - Jika total cost melebihi budget, tampilkan Budget Exceeded.
    # - Jika total cost sama dengan atau kurang dari budget, tampilkan Within Budget.
    # - Jika jumlah token atau budget negatif, tampilkan Invalid Input.

# TODO: Validate inputs.
# TODO: Calculate input and output costs.
# TODO: Calculate total cost.
# TODO: Determine budget status.
# TODO: Print the results.


## Expected output:
    # Input cost: $0.0075
    # Output cost: $0.0120
    # Total cost: $0.0195
    # Status: Within Budget

