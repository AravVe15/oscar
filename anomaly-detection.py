from datetime import datetime

def parsing_function(filepath):
    cleaned = []
    prefix_hostname = "HostName: "
    prefix_timestamp = "DateTime: "
    prefix_cpu = "CPU = "
    prefix_disk = "Disk = "
    prefix_confidence = "Inference_Confidence = "
    with open(filepath, 'r') as file:
        for line in file:
            if line == "\n":
                continue
            else:
                entries = line.split(' | ')
                cleaned_device = entries[0].removeprefix(prefix_hostname)
                cleaned_time = entries[1].removeprefix(prefix_timestamp)
                cleaned_cpu = entries[2].removeprefix(prefix_cpu)
                cleaned_disk = entries[3].removeprefix(prefix_disk)
                cleaned_confidence = entries[4].removeprefix(prefix_confidence).strip()
                cleaned_entry = {
                    "hostname": cleaned_device,
                    "timestamp": cleaned_time,
                    "cpu": cleaned_cpu,
                    "disk": cleaned_disk,
                    "confidence": cleaned_confidence
                }
                cleaned.append(cleaned_entry)
    return cleaned

def most_recent(logs):
    deviceMap = {}
    for log in logs:
        if log['hostname'] not in deviceMap:
            deviceMap[log['hostname']] = [log['timestamp'], log['cpu'], log['disk'], log['confidence']]
        else:
            new_time = datetime.strptime(log['timestamp'].strip(), "%Y-%m-%d %H:%M:%S.%f")
            existing_time = datetime.strptime(deviceMap[log['hostname']][0].strip(), "%Y-%m-%d %H:%M:%S.%f")
            if new_time > existing_time:
                deviceMap[log['hostname']][0] = log['timestamp']
    return deviceMap


def anomaly_detector(deviceMap, threshold_cpu, threshold_disk, threshold_confidence, stale_time):

    anomalies = []

    for hostname, data in deviceMap.items():
        timestamp = datetime.strptime(data[0].strip(), "%Y-%m-%d %H:%M:%S.%f")
        cpu = float(data[1])
        disk = float(data[2])
        confidence = float(data[3])
    
        if cpu > threshold_cpu:
            anomalies.append({"hostname": hostname, f"reason": f"CPU > {threshold_cpu}", "timestamp": data[0]})

        if disk > threshold_disk:
            anomalies.append({"hostname": hostname, f"reason": f"disk > {threshold_disk}", "timestamp": data[0]})

        if confidence < threshold_confidence:
            anomalies.append({"hostname": hostname, f"reason": f"confidence > {threshold_confidence}", "timestamp": data[0]})

        if (datetime.now() - timestamp).seconds > stale_time:
            anomalies.append({"hostname": hostname, f"reason": f"stale device", "timestamp": data[0]})


    return anomalies


getlist = parsing_function(r"C:\Users\Arav Verma\oscarSort-P1\device_fleet.log")
mapping = most_recent(getlist)
aanomoly = anomaly_detector(mapping, 60,80,0.5,30)

print(aanomoly)

