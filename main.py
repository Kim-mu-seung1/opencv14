#main.py
from rps import *
#from test import test_match
def main():

    while True:
        choice = game.show_menu()
        
        match choice:
            case "1": capture.run()
            case "2": prepare_dataset.run()
            case "3": train.run()
            case "4": game.run()
            case "7": model_transfer.run() # 전이학습한걸로 게임
            case "8": train_transfer.run() # 전이학습
            case "9": evaluate.run()
            case "0": break
            case _: print("잘못된 메뉴입니다.")

if __name__ == "__main__":
    main()
    # x,y = map(int, input("x, y 좌표를 입력하세요 : ").split(","))
    # print(test_match((x,y)))
    
