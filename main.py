from frontend.screens import main     # 시작 함수 가져오기


if __name__ == "__main__":
    try:
        main()                        # 시작
    except (KeyboardInterrupt, EOFError):
        print("\n프로그램을 종료합니다.")