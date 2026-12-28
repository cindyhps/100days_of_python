# Information starter (based what i got and understand about it)

## Make program who chosing LLM based on query complexity, authorization and budget
### Model 

# Hypothesis scenario models: 
# "model":{
#     "small":{
#         "complexity_supported": "low",
#         "estimate_cost": "$0.005"
#     },
#     "medium":{
#         "complexity_supported": "low-medium",
#         "estimate_cost": "$0.020"
#     },
#     "large":{
#         "complexity_supported": "low-high",
#         "estimate_cost": "$0.080"
#     }
# }

### Business Requirements:
# 1. The program should validate the query input, auth, complexity and budget first.
# 2. Then chosing cheaper model based on complexity.
# 3. Dont choose the pricey model, only based on usage 

### Expected Output:
# 1. Query: "Investigate the mysterious letter"
# 2. Query Complexity: low | medium | high
# 3. Available Budget: > 0  (based on input user)
# 4. User is authorized: True | False
# 5. Selected Model and status eligible: (small: eligible|not) | (medium: eligible|not) | (large: eligible|not)
# 6. Router Output_is_acceptable: low | medium | high 
# 7. Router Output_is_not_acceptable: insufficient budget | unauthorized | invalid query | over budget
# 8. [Additional] Heuristic Scoring (Complexity Query) 
    # - Reasoning depth: seberapa dalam penalaran yang diperlukan.
    # - Task count: jumlah pekerjaan dalam satu query.
    # - Context dependency: seberapa banyak informasi tambahan yang dibutuhkan.
    # - Tool dependency: apakah membutuhkan external tools.
    # - Domain difficulty: tingkat kesulitan pengetahuan yang diperlukan.
        ## C = 0.30R + 0.20T + 0.20D + 0.15E + 0.15K -> cuman buat latihan aja
        ## Low: 0-3. Medium: 4-6. High: 7-10.

## Auth Acc
import sys

authorized_user: str = "Admin"
user_input: str = input("Who is you? ")
is_authorized: bool = user_input == authorized_user

if is_authorized:
    print("User is authorized.")
else:
    print("User is not authorized.")
    sys.exit(1)

# -------------------------------------

## Budget
budget = float(input("Enter your budget: $"))
if budget <= 0:
    print("Invalid budget")
    sys.exit(1)
    
# -------------------------------------

## Input-Output Query (Simple Query Analyzer)
query:str = input("Enter your query: ")
character_count = len(query)
word_count = len(query.split())

print (f"Query: {query}")
print (f"Character Count: {character_count}")
print (f"Word Count: {word_count}")

word_count_threshold = len(query.split())
if word_count_threshold <= 5:
    complexity = "low"
elif word_count_threshold <= 10:
    complexity = "medium"
else:
    complexity = "high"

print (f"Query Complexity: {complexity}")

# -------------------------------------

## costing 

small_model_cost: float|str = 0.005
medium_model_cost: float|str = 0.020
large_model_cost: float|str = 0.080

# -------------------------------------

## Router and Budget definitions

prefix:str = "The recommendation model is "

if complexity == "low" and budget >= small_model_cost: 
    router_output = f"{prefix}Low Model with Small Output"
elif complexity == "medium" and budget >= medium_model_cost: 
    router_output = f"{prefix}Medium Model with Medium Output"
elif complexity == "high" and budget >= large_model_cost: 
    router_output = f"{prefix}High Model with Large Output"
elif complexity == "high" and (budget <= large_model_cost or medium_model_cost or small_model_cost):
    router_output = "insufficient budget for the model cost"
else: 
    print("Insufficient Budget for the model cost")


# -------------------------------------

## Model Selection
print(f"The final analysis is {router_output}")
