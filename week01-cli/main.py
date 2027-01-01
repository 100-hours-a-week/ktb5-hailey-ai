import click
import time
from dice import dice
from rsp import rsp

# 게임 함수
@click.command()
def play():
    # 게임 설정
    
    while True:
        try:
            stairs = int(input("계단의 전체 개수를 입력해 주세요: "))

            if stairs > 0:
                break

            print("0보다 큰 정수를 입력해 주세요.")
        except ValueError:
            print("0보다 큰 정수를 입력해 주세요.")

    print(f"총 {stairs}칸입니다.")
    time.sleep(0.5)

    # 주사위 결과
    up, down = dice()

    # 게임 시작
    position = 0
    time.sleep(0.5)
    print("\n게임을 시작합니다.")
    time.sleep(0.5)

    while position < stairs:
        time.sleep(0.5)
        print(f"\n현재 위치: {position}칸")
    
        state = rsp()

        if state == "사용자가 이겼습니다":
            position = min(position + up, stairs)
        elif state == "사용자가 졌습니다":
            position = max(position - down, 0)
        else:
            position += 0   

    print(f"\n {stairs}칸에 도착했습니다. 게임을 종료합니다.")


if __name__ == "__main__":
    play()