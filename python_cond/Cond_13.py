'''
13.	Given the status of three LEDs (on/off as 1/0), print which LEDs are ON. If all are off, print "All LEDs off".
Input: 0, 1, 0
Output: LED2 ON


'''
led1, led2, led3 = 0, 1, 0

any_on = False

if led1 == 1:
    print("LED1 ON")
    any_on = True
if led2 == 1:
    print("LED2 ON")
    any_on = True
if led3 == 1:
    print("LED3 ON")
    any_on = True

if not any_on:
    print("All LEDs off")