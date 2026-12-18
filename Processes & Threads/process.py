import os 
import multiprocessing

''' 
Create a process, and a child process and get their 
respective PID. 
'''

# function that the child process executes
def say_hi():
    process_name = multiprocessing.current_process().name
    print(f"Child process name:  {process_name} | Child PID: {os.getpid()}")
    print("Child process finished!")



if __name__ == "__main__":

    print("Creating the parent process...")
    print(f"Parent PID:  {os.getpid()}")

    # creates a child process object responsible for executing say_hi function
    firstProcess = multiprocessing.Process(target=say_hi, name="First Process")

    # Starts the child process, executing the target function say_hi
    # python launches the child process firstProcess
    firstProcess.start()

    # make the parent process wait for the child to finish executing
    firstProcess.join(5)

    # Check if the child process is still running
    print("Is the child process still running?: ", firstProcess.is_alive())