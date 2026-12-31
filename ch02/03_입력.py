""" 챕터 02 - input의 반환값
"""

값 = input("나이: ") # 입력한 내용운 항상 문자열(str)

print("입력값 :", repr(값)) # repr() - 문자열이면 따옴표까지 출력
print("자료형 :", type(값).__name__)
print("길이 :", len(값))
print()
print("문자열로 더한 결과 :", 값 + "1")
print("정수로 더한 결과 :", int(값) + 1)




























# 값 = input("나이: ") # 입력한 내용운 항상 문자열(str)

# print("입력값 :", repr(값)) # repr() - 문자열이면 따옴표까지 출력
# print("자료형 :", type(값).__name__)
# print("길이 :", len(값))
# print()
# print("문자열로 더한 결과 :", 값 + 1)
# print("정수로 더한 결과 :", int(값) + 1)

# 나이: 20
# 입력값 : '20'
# 자료형 : str
# 길이 : 2

# Traceback (most recent call last):
#   File "c:\dev\ds\ch02\03_입력.py", line 10, in <module>
#     print("문자열로 더한 결과 :", 값 + 1)
#                                   ~~~^~~
# TypeError: can only concatenate str (not "int") to str

# 값에서 int str로 형태가 달라 오류