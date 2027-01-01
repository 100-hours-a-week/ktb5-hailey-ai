import random
import time

# 주사위 던지기 함수
def dice():

    # 주사위 던질 준비
    answer = input("\n'주사위'를 입력해 주세요:")
    while answer != '주사위':
        answer = input("올바르지 않은 내용입니다. 다시 입력해 주세요:")

    # 주사위 총 2번 던지기
    for i in range(2):
        time.sleep(0.5)
        print(f"\n{i+1}번째 주사위 돌리는 중")

        for j in range(3):
            print(".", end = "", flush = True)
            time.sleep(0.8)
            
        if i == 0:
            up = random.randint(1, 6)
            print(f"\n{up}!")
            time.sleep(0.5)
            print(f"\n이기면 {up}칸 올라갑니다.")
            time.sleep(0.5)
        else:
            down = random.randint(1, 6)
            print(f"\n{down}!")
            time.sleep(0.5)
            print(f"\n지면 {down}칸 내려갑니다.")
            time.sleep(0.5)
    return up, down