# python-security-basics

My first Python exercises from the cybersecurity course at ATEC (UC00606). Each one uses a small security example to practise conditions, loops and input validation. The messages are in Portuguese.

| File | What it does |
|---|---|
| `Ex1.py` | Classifies a CVSS score by severity |
| `Ex2.py` | Checks if a password is too old for the account type |
| `Ex3.py` | Identifies common network ports |
| `Ex4.py` | Sets an alert level from the amount of exfiltrated data |
| `Ex5.py` | Flags obsolete operating systems |
| `Ex6.py` | Adds up packet sizes and calculates the average |
| `Ex7.py` | Applies simple filtering rules to 35 packets |
| `Ex8.py` | Validates a badge number |
| `Ex9.py` | Login with a limit of 3 attempts |

## How to use

Python 3.10 or newer.

```bash
python Ex1.py
```

`Ex9.py` reads the password from the `APP_PASSWORD` environment variable.
