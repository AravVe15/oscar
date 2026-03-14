import time
from datetime import datetime, timedelta
import random

def device(filename, devices):

    for device in devices:
        AI_inference = random.uniform(0,1)
        cpu = random.uniform(1,100)
        disk = random.uniform(1,100)
        timestampBuffer = random.randint(1,15)
        device_id = random.randint(20000,30000)
        timestamp = datetime.now() - timedelta(minutes= timestampBuffer)
        with open(filename, 'a') as file:
            file.write(f"HostName: {device} | DateTime: {timestamp} | CPU = {cpu} | Disk = {disk} | Inference_Confidence = {AI_inference}\n\n")
            

    time.sleep(10)

while True:
    device("/oscar-workspace/device_fleet.log", [1,2,3,4,5,6,7,8,9,10])

