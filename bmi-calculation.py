

def get_user_inputs():
    weight = float(input("Enter you weight (kg) :"))
    height = float(input("Enter you height (m) :"))
    return weight, height


def calculate_bmi(weight, height):
    return weight // (height ** 2)


def get_bmi_result(bmi):
    print(f"BMI : {bmi}\n result:")
    if bmi < 18.5:
        print("Under Weight")
    elif 18.5 <= bmi < 25:
        print("Normal")
    elif 25 <= bmi < 30:
        print("Over Weight")

    elif 30 <= bmi < 35:
        print("Obease")
    else:
        print("Extremely Obese")


def main():
    weight, height = get_user_inputs()
    bmi = calculate_bmi(weight, height)
    get_bmi_result(bmi)


main()
