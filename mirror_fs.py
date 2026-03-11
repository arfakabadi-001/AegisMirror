import random

directories = [
    "finance_logs",
    "employee_records",
    "server_backups",
    "admin_data",
    "confidential_docs"
]

fake_files = {
    "admin_data": "admin: ******",
    "finance_logs": "Financial report data",
    "employee_records": "Employee list",
    "server_backups": "Backup archive",
    "confidential_docs": "Restricted file"
}

def list_files():
    return random.sample(directories, len(directories))


def read_file(filename):
    return fake_files.get(filename, "File not found")