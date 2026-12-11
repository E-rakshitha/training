# Task-2
#--------
# update ATM - pin example
# create a pin_history.log file - append mode
#to track all user entries - validpin/invalidpin/pinblocked into pin_history.log
#file
#----
import time
time.ctime()

pin_history_file = 'pin_history.log'

def log_pin_entry(entry):
    with open(pin_history_file, 'a') as f:
        f.write(f"{time.ctime()} - {entry}\n")

def main():
    while True:
        pin = input("Enter your ATM pin: ")
        if pin == "1234":
            log_pin_entry("validpin")
            print("Access granted")
            break
        else:
            log_pin_entry("invalidpin")
            print("Invalid pin")

if __name__ == "__main__":
    main()