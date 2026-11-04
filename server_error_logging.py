server_logs = {
    "web01": [200, 500, 200, 503],
    "web02": [404, 200, 500, 500],
    "web03": [500, 500, 503, 200, 500],
    "web04": [200, 404, 503, 200, 500, 500]
}

error_counts = {}
current_largest = None
most_errors = 0
servers_with_most_errors = []

for server, status_codes in server_logs.items():
    for status_code in status_codes:
        if status_code >= 500:
            if server in error_counts:
                error_counts[server] += 1
            else:
                error_counts[server] = 1

for web_server, errors in error_counts.items():
    if errors > most_errors:
        most_errors = errors
        servers_with_most_errors = [web_server]
        
    elif errors == most_errors:
        servers_with_most_errors.append(web_server)



print(error_counts)
print(f"The server with the most error counts is {servers_with_most_errors} errors")