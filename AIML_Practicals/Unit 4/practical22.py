# Experiment 22: Write a Python program to implement a
# probabilistic model that predicts weather conditions
# based on humidity and temperature observations.

humidity = int(input("Enter humidity: "))
temp = int(input("Enter temperature: "))

if humidity >= 70 and temp <= 30:
    rain = 0.8
elif humidity >= 50:
    rain = 0.5
else:
    rain = 0.1

sunny = 1 - rain

print("Rain Probability:", round(rain * 100), "%")
print("Sunny Probability:", round(sunny * 100), "%")

if rain > sunny:
    print("Prediction: Rainy")
elif sunny > rain:
    print("Prediction: Sunny")
else:
    print("Prediction: Equally likely")