trust_score:str = "60"

try:
    trust_score = int(trust_score)
except ValueError:
        print("Invalid score.")
if not 0 <= trust_score <= 100:
    relationship_status = "invalid score"
elif trust_score >= 90:
    relationship_status = "Soulmate"
elif trust_score >= 70 and trust_score < 90:
    relationship_status = "Close Friend"
elif trust_score >= 40 and trust_score < 70:
    relationship_status = "Friend"
elif trust_score >= 20 and trust_score < 40:
    relationship_status = "Acquaintance"
elif trust_score < 20:
    relationship_status = "Stranger"
    

print(relationship_status)
