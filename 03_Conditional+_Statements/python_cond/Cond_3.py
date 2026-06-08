'''

3.	Enter a temperature and print "Overheat" (>75°C), "Normal" (25-75°C), or "Low Temp" (<25°C).
Input: 18
Output: Low Temp


'''
temperature = 18

if temperature > 75:
    print("Overheat")
elif 25 <= temperature <= 75:
    print("Normal")
else:
    print("Low Temp")