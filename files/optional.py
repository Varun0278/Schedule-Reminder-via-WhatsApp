import pywhatkit

PHONE_NO = "+91"
MASSAGE = "Good Morning"
Time = {'Hour': 21, 'Minutes': 26}

try:
    pywhatkit.sendwhatmsg(PHONE_NO, MASSAGE, Time['Hour'], Time['Minutes'])
    print("Successfully Sent!")

except Exception as e:
    print(f"An error occurred: {e}")
