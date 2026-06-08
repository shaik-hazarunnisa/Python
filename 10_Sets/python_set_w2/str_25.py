"""
25.	Convert Numeric Words to Actual Numbers
Explanation: Replace words like 'one', 'two' with their numeric equivalents.
Input: "I have one apple and two oranges."
Expected Output: "I have 1 apple and 2 oranges."


"""
import re

s="I have one apple and two oranges."
words={"one":"1","two":"2","three":"3","four":"4","five":"5","six":"6","seven":"7","eight":"8","nine":"9","zero":"0"}

result=re.sub(r'\b(one|two|three|four|five|six|seven|eight|nine|zero)\b',
              lambda m: words[m.group()],s)

print(result)