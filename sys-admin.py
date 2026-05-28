import os
import subprocess

print("--- Running Command: os.system ---")
# Uses the os module to run a basic string command (ls lists files)
os.system("ls")

print("\n--- Running Command: subprocess.run List Structure ---")
# Recommended modern method: takes arguments as a clean list
subprocess.run(["ls"])

print("\n--- Running Command: subprocess.run with Flag ---")
# "-l" provides long listing details (permissions, sizes, dates)
subprocess.run(["ls", "-l"])

print("\n--- Running Command: Target Directed Subprocess ---")
# Runs ls -l specifically on the car_fleet.csv file
subprocess.run(["ls", "-l", "car_fleet.csv"])

print("\n--- Gathering Active Kernel Details ---")
command = "uname"
commandArgument = "-a"
print(f'Gathering system information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])

print("\n--- Monitoring Application Execution Process Stack ---")
command = "ps"
commandArgument = "-x"
print(f'Gathering active process information with command: {command} {commandArgument}')
subprocess.run([command, commandArgument])