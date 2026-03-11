suspicious_keywords = [
    "sudo",
    "passwd",
    "shadow",
    "admin",
    "password",
    "root",
    "../",
    "chmod",
    "ssh",
    "wget"
]

def detect_intrusion(command):

    command = command.lower()

    for keyword in suspicious_keywords:
        if keyword in command:
            return True

    return False