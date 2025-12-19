# bmi calculator
import math

height = float(input("enter your height in (cms):"))
weight = float(input("enter your weight in (Kgs):"))

height = height/100

min_bmi= 18.5
max_bmi = 25

#min or max weight for the given height
min_weight = min_bmi*height*height
max_weight = max_bmi*height*height

# if underweight or overweight this applies
#weight_toGain = min_weight-weight
#weight_toLose = weight-max_weight

BMI = weight/(height*height)

#print(f"your BMI is {round(BMI)}")

#if BMI > 18.5 and BMI < 25:
#    print("you have a healthy BMI range" + " " +  str(round(BMI)))

if BMI > max_bmi:
    weight_toLose = weight-max_weight
    print(f"your BMI is {round(BMI)}")
    print("your are overweight")
    print("you need to lose weight",round(weight_toLose,2), "kg to reach the healthy BMI")
    print("Healthy BMI range: 18.5 kg/m2 - 25 kg/m2")

elif BMI < min_bmi:
    weight_toGain = min_weight - weight
    print(f"your BMI is {round(BMI)}")
    print("you are underweight")
    print("you need to gain",round(weight_toGain,2), "kg to reach the healthy BMI")
    print("Healthy BMI range: 18.5 kg/m2 - 25 kg/m2")
else:
    print("you have a healthy BMI range" + " " + str(round(BMI)))
    #print("you have a Unhealthy BMI range" + " " + str(round(BMI)))
    #print("Healthy BMI range: 18.5 kg/m2 - 25 kg/m2")







