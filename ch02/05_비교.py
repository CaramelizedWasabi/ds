""" 챕터 02 - 비교와 논리
"""

"""
점수 = 75
출석 = 18
"""
점수 = input("점수")
출석 = input("출석") 

print(int(점수) >= 60)
print(int(점수) == 75)
print(int(점수) != 75)
print(60 <= int(점수) < 90)

print()
print(int(점수) >= 60 and int(출석) >=20) # 둘 다 참일 때만 참
print(int(점수) >= 60 or int(출석) >= 20) # 하나만 참이어도 참
print(not (int(점수) >=60)) #참 -> 거짓, 거직 -> 참
print()
결과 = int(점수) >=60
print("결과 =", 결과, " 자료형 =", type(결과).__name__)
