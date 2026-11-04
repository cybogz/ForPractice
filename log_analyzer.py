import json

filename = 'server_logs.json'

with open(filename) as file_object:
    server_logs = json.load(file_object)

    error_counts = {}
    highest_error_count = 0
    server_with_highest_error = []
    
    for server, status_codes in server_logs.items():
        error_counter = 0

        for status_code in status_codes:
            if status_code >= 500:
                error_counter += 1

        error_counts[server] = error_counter
        print(f"{server} has {error_counter} errors")
  
    for server, error in error_counts.items():
        if error > highest_error_count:
            highest_error_count = error
            server_with_highest_error = [server]
        elif error == highest_error_count:
            server_with_highest_error.append(server)
    
    print(f"Highest error count: {highest_error_count}")
    print(f"Server/s with the most errors: {server_with_highest_error}")





