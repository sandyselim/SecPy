import re
from collections import Counter
import logging

FAILED_LOGIN_PATTERN= re.compile(
    r"LOGIN_FAILED user=(\S+)"
)

SUCCESS_PATTERN = re.compile(
r"LOGIN_SUCCESS user=(\S+)"
)

def analyze_log(file_path):

    failed_users=Counter()
    succesful_logins=0
    failed_logins=0

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        for line in file:
            failed_match= FAILED_LOGIN_PATTERN.search(line)

            if failed_match:
                user= failed_match.group(1)
                failed_users[user]+=1
                failed_logins+=1
                continue

            success_match= SUCCESS_PATTERN.search(line)
            if success_match:
                succesful_logins+=1


    return{
        "successful_logins": succesful_logins,
        "failed_logins": failed_logins,
        "failed_users": failed_users
    }            


def detect_suspicious_activity(results, threshold=3):
    suspicious={}

    for user, count in results["failed_users"].items():

        if count >= threshold:
            suspicious[user]=count
        return suspicious    


results= analyze_log(
    "sample_data/security.log"
)

print("LOG ANALYSIS")
print("=============")

print(
    "Successful logins:",
    results["successful_logins"]
    )

print(
 "Failed logins:",
 results["failed_logins"]
)

print("\nFailed login counts:")

for user, count in results["failed_users"].items():
    print(f"{user}:{count}")

suspicious=detect_suspicious_activity(results)    

print("\nPotentially Suspicious Activity:")

for user, count in suspicious.items():
    print(f"- {user}: {count} failed attempts")