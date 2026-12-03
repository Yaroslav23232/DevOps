

def log_read(file_path):
    log_counter = 0
    with open(file_path, "r") as file:
        for line in file:  
            log_counter += 1
    return log_counter


def log_levels(file_path):
    log_levels = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }
    with open(file_path, "r") as file:
        for line in file:
            if "INFO" in line:
                log_levels["INFO"] += 1
            elif "WARNING" in line:
                log_levels["WARNING"] += 1
            elif "ERROR" in line:
                log_levels["ERROR"] += 1
    return log_levels

def extract_errors(file_path):
    error_lines = []
    with open(file_path, "r") as file:
        for line in file:
            if "ERROR" in line:
                error_lines.append(line.strip())
        return error_lines

def extract_usernames(file_path):
    users = set()
    with open(file_path, "r") as file:
        for line in file:
              for part in line.split():
                 if part.startswith("user="):
                     username=part.split("=", 1)[1]
                     users.add(username)
                 return users
    
def main():
    log_count= log_read("app_log.txt")
    print(f"total number of lines: {log_count}")

    levels_count = log_levels("app_log.txt")
    print(f"Log levels: {levels_count}")

    name_error = extract_errors("app_log.txt")
    print(f"ERROR lines: {name_error}")

    username_part = extract_usernames("app_log.txt")
    print(f"user plus second part: {username_part}")
if __name__ == "__main__":
    main()

