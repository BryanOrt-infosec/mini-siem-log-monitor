# Mini SIEM Log Monitoring Project

## Overview

This project simulates a simplified Security Information and Event Management (SIEM) system used by Security Operations Centers (SOC) to monitor logs and detect suspicious activity.

The Python script analyzes a log file and identifies indicators such as failed login attempts and critical alerts.

This project demonstrates how security analysts monitor system logs to detect potential threats.

---

## Objective

The objective of this project is to demonstrate foundational cybersecurity skills related to:

- Log monitoring
- Threat detection
- Security event analysis
- Basic SIEM logic

---

## Technologies Used

- Python 3
- Linux (Ubuntu)
- Log parsing techniques
- Git & GitHub

---

## Project Structure

```
mini-siem-log-monitor
│
├── logs
│   └── sample_log.log
│
├── screenshots
│   ├── 01-project-folders.png
│   ├── 02-log-file.png
│   ├── 03-script-run.png
│   ├── 04-detection-results.png
│   └── 05-project-structure.png
│
├── siem_monitor.py
│
└── README.md
```

---

## Investigation Steps

### 1. Create Project Workspace

Commands used:

```
mkdir mini-siem-log-monitor
cd mini-siem-log-monitor
mkdir logs
mkdir screenshots
ls
```


---

### 2. Review the Log File

The log file contains simulated system events including failed login attempts and critical alerts.

Command used:

```
cat logs/sample_log.log
```

![Log File](screenshots/01-log-file.png)

---

### 3. Run the SIEM Monitoring Script

The Python script analyzes the log file and searches for suspicious activity.

Command used:

```
python3 siem_monitor.py
```

![Script Execution](screenshots/02-script-run.png)

---

### 4. Detection Results

The script identifies indicators such as:

- Failed login attempts
- Critical alerts

These detections simulate how a SIEM system flags suspicious events.

![Detection Results](screenshots/03-detection-results.png)

---

### 5. Final Project Structure

The final structure of the project ensures the code, logs, and screenshots are organized clearly.

Command used:

```
ls
```

![Project Structure](screenshots/04-project-structure.png)

---

## Skills Demonstrated

This project demonstrates the following cybersecurity skills:

- Log analysis
- Python scripting
- Security monitoring concepts
- Threat detection logic
- Linux command-line usage

---

## Conclusion

This project demonstrates how a simple Python script can simulate the basic functionality of a SIEM system by analyzing log data and identifying potential security threats.

While simplified, the project reflects the core monitoring concepts used in Security Operations Centers (SOC) to detect suspicious activity.
