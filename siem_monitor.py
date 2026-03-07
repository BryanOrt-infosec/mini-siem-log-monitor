log_file = "logs/sample_log.log"

failed_logins = 0
critical_alerts = 0

with open(log_file, "r") as file:
    for line in file:
        if "Failed login" in line:
            failed_logins += 1
        if "CRITICAL" in line:
            critical_alerts += 1

print("SIEM Analysis Results")
print("---------------------")
print("Failed login attempts:", failed_logins)
print("Critical alerts:", critical_alerts)
