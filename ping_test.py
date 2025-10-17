#!usr/bin/python3

#JORDAN SHAHAR 9/11/2025
import subprocess #this module is needed in order to run collands through the terminal

subprocess.run(["clear"])
print("-----~-----Welcome to the Ping Test Script!-----~-----")

choice = input("1. Display the default gateway\n2. Test Local Connectivity\n3. Test Remote Connectivity\n4. Test DNS Resolution\n5. Exit/quit the script\n\n") #ask user for input, giving list of choices

while(choice!="5"):
	if(choice == "1"):
		print("\n-----~-----Default Gateway:-----~-----\n")
		subprocess.run(["ip","r"]) #prints out default gatewat using command "ip r"
		print()
	elif(choice == "2"):
		print("\n-----~-----Local Connectivity-----~-----\n")
		result = subprocess.run(["ping","-c","2","127.0.0.1"], capture_output = True) #pings loopback address to test local connectivity, captures output to see if ping was successful
		if(result.returncode == 0): #if ping returned, print as such
			print("\nPing was successful!\n")
		else:
			print("\nPing was a failure!\n")
	elif(choice == "3"):
		print("\n-----~-----Remote Connectivity-----~-----\n")
		result = subprocess.run(["ping","-c","2","129.21.3.17"], capture_output = True) #pings RIT's DNS server to test for remote connectivity, captures output to see if ping was successful
		if(result.returncode == 0):
			print("\nPing was successful!\n")
		else:
			print("\nPing was a failure!\n")
	elif(choice == "4"):
		print("\n-----~-----DNS Resolution-----~-----\n")
		result = subprocess.run(["ping","-c","2","www.google.com"], capture_output = True) #pings Google.com's web address to determine if DNS can resolve hostname to IP address
		if(result.returncode == 0):
			print("\nPing was successful!\n")
		else:
			print("\nPing was a failure!\n")
	else:
		print("\n-----!!!-----ERROR: INVALID-----!!!-----\n") #return invalid if input isn't integer from 1-5
	print("\n-----~-----\n")
	choice = input("1. Display the default gateway\n2. Test Local Connectivity\n3. Test Remote Connectivity\n4. Test DNS Resolution\n5. Exit/quit the script\n\n")
