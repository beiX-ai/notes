class Student(object):
    def __init__(self, name, gender):
        self.name = name
        self.__gender = None
        self.set_gender(gender)

    def get_gender(self):
        return self.__gender

    def set_gender(self, gender):
        if gender not in ('male', 'female'):
            raise ValueError('性别必须是 "male" 或 "female"')
        self.__gender = gender

bart = Student('Bart', 'male')

if bart.get_gender() != 'male':
    print('测试失败!')
else:
    bart.set_gender('female')
    if bart.get_gender() != 'female':
        print('测试失败!')
    else:
        print('测试成功!')

try:
    bart.set_gender('unknown')  
    print('测试失败!')          
except ValueError:
    print('非法参数已被拒绝')
       
 