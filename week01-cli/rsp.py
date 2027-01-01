import random
import time

# 가위바위보 함수     
def rsp():
    import random

    # 사용자의 가위바위보 선택
    choices = ["가위", "바위", "보"]
    user_choice = input("\n가위, 바위, 보 중 하나를 선택해 주세요:")
    while user_choice not in choices:
        user_choice = input("올바르지 않은 내용입니다. 다시 입력해 주세요: ")
    print(f"\n사용자 선택: {user_choice}")
    time.sleep(0.7)

    # 컴퓨터의 가위바위보 선택
    computer_choice = random.choice(choices)
    print(f"컴퓨터 선택: {computer_choice}")
    time.sleep(0.7)

    win = "사용자가 이겼습니다"
    lose = "사용자가 졌습니다"
    draw = "비겼습니다"

    # 경우의 수에 따른 결과
    if user_choice == "가위" and computer_choice == "보":
        state = win
        print(state)
        time.sleep(0.5)
    elif user_choice == "바위" and computer_choice == "가위":
        state = win
        print(state)
        time.sleep(0.5)
    elif user_choice == "보" and computer_choice == "바위":
        state = win
        print(state)
        time.sleep(0.5)
    elif user_choice == computer_choice:
        state = draw
        print(state)
        time.sleep(0.5)
    else:
        state = lose
        print(state)
        time.sleep(0.5)
    return state