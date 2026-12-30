# 1. 은행 계좌 관리 프로그램. (제출 파일명: bankaccount.py)
# n BankAccount 클래스를 설계하고, 아래 4개의 기능을 구현하시오.
# ü def __init__(self, name):
# - 생성자 구현, 은행 이름(‘KDT Bank’) 입력
# - self.__balance=0으로 시작 (통장 잔액 변수, private 변수)
# ü def deposit(self, amount):
# - 입금 기능 메소드
# - 10,000원 단위 입금 (10,000원 단위가 아닌 경우, 입금 안됨)
# ü def withdraw(self, amount):
# - 출금 기능 메소드
# - 통장 잔액이 출금 액수보다 적으면 출금 안됨
# - amount 값이 10,000원 단위가 아니면 출금 안됨
# ü def print_balance(self):
# - 은행 이름 및 통장 잔액 출력
# ü def run(self):
# - 메뉴 출력 및 메뉴 선태
# - 4개의 메뉴 출력 및 선택한 메뉴에 따른 객체의 메소드 출력 (무한 반복)
# - 1. 입금: 입금 금액 입력 후 객체의 deposit() 호출
# - 2. 출금: 출금 금액 입력 및 객체의 withdraw() 호출
# - 3. 조회: 객체의 print_balance() 호출
# - 4. 종료: 프로그램 종료
class BankAccount:
    DEPOSIT_UNIT = 10000
    WITHDRAW_UNIT = 10000

    DEPOSIT_IDX = '1'
    WITHDRAW_IDX = '2'
    PRINT_IDX = '3'
    EXIT_IDX = '4'

    def __init__(self, name):
        self.name = name
        self.balance = 0 # 통장 잔액

    def deposit(self, amount: int):
        self.amount = int(amount)
        self.balance = self.amount + self.balance
        print(f'{self.amount} 원 입금: 통장 잔액: {self.balance}')

    def withdraw(self, amount):
        self.amount = int(amount)
        self.balance -= self.amount


    def print_balance(self):
        print(f'{self.name}, 잔액:{self.balance}원')

    def run(self):
        while True:
            action_idx = input('''
                                ------------
                                KDT 은행
                                ------------
                                1. 입금
                                2. 출금
                                3. 조회
                                4. 종료
                                ------------
                                ''')
            if action_idx == self.DEPOSIT_IDX:
                while True:
                    self.amount = int(input('입금할 금액을 10000원 단위로 입력하세요:'))
                    if self.amount % 10000 != 0:
                        print('[입력 오류] 10000원 단위로 다시 입력하세요.')
                    else:
                        self.deposit(self.amount)
                        break
            elif action_idx == self.WITHDRAW_IDX:
                self.amount = int(input('출금할 금액을 10000원 단위로 입력하세요:'))
                if self.amount % 10000 != 0:
                    print('만원 단위가 아니라 출금이 불가합니다.')
                elif self.balance < self.amount:
                    print(f'통장 잔액이 부족합니다. 통장 잔액: {self.balance}')
                else:
                    self.withdraw(self.amount)
                    print(f'10,000 원 출금, 통장 잔액:{self.balance}')
            elif action_idx == self.PRINT_IDX:
                self.print_balance()
            elif action_idx == self.EXIT_IDX:
                print('종료')
                break


# bank = BankAccount(name='KDT 은행')
# bank.run()

bank2 = BankAccount(name='KDT 은행').run(self)