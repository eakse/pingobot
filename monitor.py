import subprocess
import platform
from time import sleep
from datetime import datetime
import json

outfile_name = "ping_output.txt"



def ping_host(host:str="stackoverflow.com"):
    # Determine OS-specific flag
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "4", host]
    
    # Run command
    result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode == 0:
        return result.stdout.decode()
    else:
        return result.stderr.decode()




if __name__ == "__main__":
    count = 0
    while True:
        count += 1
        ping_json = {
            "count": count,
            "timestamp": datetime.now().isoformat(),
            "stackoverflow": ping_host("stackoveradsasdasdasdflow.com"),
            "google": ping_host("google.com")
        }
        ping_result = f"{ping_json['count']:04d}: {ping_json['timestamp']}: StackOverflow\n{ping_json['stackoverflow']}\n{ping_json['count']:04d}: {ping_json['timestamp']}: Google\n{ping_json['google']}\n"
        with open(outfile_name, "a") as outfile:
            outfile.write(json.dumps(ping_json) + "\n")
        print(ping_result)
        sleep(60)
    