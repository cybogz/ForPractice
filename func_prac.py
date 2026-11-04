def calculate_average(list_of_numbers):
    total = sum(list_of_numbers)
    average = total / len(list_of_numbers)
    return average

def check_cpu_usage(cpu_usage_percentage):
    if cpu_usage_percentage > 80:
        return True
    else:
        return False


cpu_readings = [75, 85, 90, 65, 80,]

average_cpu = calculate_average(cpu_readings)
cpu_alert = check_cpu_usage(average_cpu)

if cpu_alert:
    print("WARNING: High CPU usage!")
else:
    print("CPU usage is normal")