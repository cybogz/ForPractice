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

    print(f"Heath Report: {server["name"]}")
    
    if cpu_alert:
        print("WARNING: High CPU usage!")
    if memory_alert:
        print("WARNING: High memory usage!")
    if disk_alert:
        print("WARNING: High disk usage!")


server = {
    "name": "web01",
    "cpu": 85,
    "memory": 72,
    "disk": 91
}


generate_health_report(server)