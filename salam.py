
class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def get_info(self):
        print(f"Ad: {self.name}")
        print(f"Yaş: {self.age}")
        print(f"Qiymət: {self.grade}")

    def is_passed(self):
        if self.grade >= 50:
             print("Keçdi ✅")
        else:
            print("Kəsildi ❌")


s1 = Student("Ali", 18, 88.5)
s2 = Student("Lale", 19, 48)

print("---- 1-ci tələbə ----")
s1.get_info()
s1.is_passed()

print("\n---- 2-ci tələbə ----")
s2.get_info()
s2.is_passed()



import numpy as np
import pandas as pd
import seaborn as sns
import sklearn.pyplot as plt
