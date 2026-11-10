def check_cpu_usage(cpu_usage):
    return cpu_usage > 80

def check_memory_usage(memory_usage):
    return memory_usage > 80

def check_disk_usage(disk_usage):
    return disk_usage > 90

def generate_health_report(server):
    cpu_alert = check_cpu_usage(server["cpu"])
    memory_alert = check_memory_usage(server["memory"])
    disk_alert = check_disk_usage(server["disk"])

    print(f"Health Report: {server['name']}")
    
    if not cpu_alert and not memory_alert and not disk_alert:
        print("Server status: HEALTHY")
    else:
        print("Server status: WARNING")

def analyze_server(server):
    cpu_alert = check_cpu_usage(server["cpu"])
    memory_alert = check_memory_usage(server["memory"])
    disk_alert = check_disk_usage(server["disk"])
    
    if not cpu_alert and not memory_alert and not disk_alert:
        status = "HEALTHY"
    else:
        status = "WARNING"

    report = {}

    report['name'] = server['name']
    report['cpu_alert'] = cpu_alert
    report['memory_alert'] = memory_alert
    report['disk_alert'] = disk_alert
    report['status'] = status

    return report

servers = [
    {
        "name": "web01",
        "cpu": 85,
        "memory": 72,
        "disk": 91
    },

    {
        "name": "web02",
        "cpu": 45,
        "memory": 15,
        "disk": 60
    }
]

#for server in servers:
    #generate_health_report(server)

for server in servers:
    server_report = analyze_server(server)
    print(f"{server['name']}")

    for report_key, report_value in server_report.items():
        if report_key == 'name':
            continue
        
        print(f"{report_key.replace("_"," ").title()}: {report_value}")
    
    print("\n")


