error_counts = {
    "web01": 3,
    "web02": 9,
    "web03": 7,
    "web04": 9,
    "web05": 7,
    "web06": 1
}

highest_error_count = 0
number_of_servers_with_errors = 0
total_amount_of_errors = 0

servers_with_most_errors = []
critical_servers = []

for server, error in error_counts.items():
    if error >= 5:
        number_of_servers_with_errors += 1
        total_amount_of_errors += error
    if error >= 8:
        critical_servers.append(server)
    #puts server with highest error in a list. will add servers to the list if theres a tie
    if error > highest_error_count:
        highest_error_count = error
        servers_with_most_errors = [server]
    elif error == highest_error_count:
        servers_with_most_errors.append(server)
    
#print statement

if critical_servers:   #any server with 8 or more errors
    for server in critical_servers:
        print(f"CRITICAL: {server} has {error_counts[server]} errors")
else:
    print("OK: No servers have reached the critical error threshold")

print(f"Servers with the highest error count: {servers_with_most_errors}")
print(f"Number of servers with at least 5 errors: {number_of_servers_with_errors}")
print(f"Total errors across affected servers: {total_amount_of_errors}")
print(f"Highest error count: {highest_error_count}")

