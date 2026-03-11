# AegisMirror – Cyber Deception Platform

AegisMirror is a cybersecurity prototype designed to demonstrate the concept of **deception-based defense**. Instead of simply blocking suspicious activity, the system redirects attackers into a **simulated environment** where their behavior can be observed, logged, and analyzed without exposing real system resources.

The objective is to transform a potential attack into an opportunity for **threat intelligence collection**.

---

## Problem Statement

Many cyberattacks begin with reconnaissance, credential probing, or attempts to access sensitive system files. Traditional security systems either allow or block requests, which often prevents security teams from understanding how attackers operate.

Without observing attacker behavior, it becomes difficult to identify patterns, techniques, or vulnerabilities that attackers attempt to exploit.

---

## Proposed Solution

AegisMirror introduces a deception-based approach. When suspicious commands or actions are detected, the system presents the attacker with a **mirrored environment containing decoy files and simulated data**. 

While the attacker believes they are interacting with a real system, the platform quietly records all activity for analysis.

This allows defenders to:

- observe attacker behavior
- track suspicious command usage
- gather evidence of intrusion attempts
- study attack patterns safely

---

## Key Features

### Intrusion Detection
The system analyzes incoming commands and checks for suspicious patterns such as attempts to access privileged files or system credentials.

### Deception Environment
A simulated file system is presented to the user, containing realistic but fake system data designed to trap attackers.

### Threat Logging
All commands are logged along with the source IP address and timestamp, creating a record of suspicious activity.

### Security Monitoring Dashboard
A dashboard displays attack attempts and summarizes the number of interactions from different sources.

---

## Technologies Used

- Python  
- Flask  
- SQLite  
- HTML  
- CSS  
- JavaScript  

---

## Future Enhancements

- AI-generated dynamic deception responses  
- Advanced anomaly detection  
- Real-time attack analytics  
- Integration with larger cybersecurity monitoring systems  

---

## Author

Arfa Kabadi

---

## Note

This project is a prototype developed for educational and ideathon demonstration purpose.