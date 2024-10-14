class Person:
    def __init__(self, person_id, name, city):
        self.__id = person_id
        self.__name = name
        self.__city = city

    def get_id(self):
        return self.__id
    def set_id(self,person_id):
        self.__id = person_id

    def get_name(self):
        return self.__name
    def set_name(self,name):
        self.__name = name

    def get_city(self):
        return self.__city
    def set_city(self,city):
        self.__city = city

    def toString(self):
        return f"ID: {self.__id}, Name: {self.__name}, City: {self.__city}"

class Student(Person):
    def __init__(self, person_id, name, city, formation, level):
        Person.__init__(self, person_id, name, city)
        self.__formation = formation
        self.__level = level

    def get_formation(self):
        return self.__formation
    def set_formation(self,formation):
        self.__formation = formation

    def get_level(self):
        return self.__level
    def set_level(self,level):
        self.__level = level

    def toString(self):
        return f"{Person.toString(self)}, Formation: {self.__formation}, Level: {self.__level}"

class Employee(Person):
    def __init__(self, person_id, name, city, sal, job):
        Person.__init__(self, person_id, name, city)
        self.__sal = sal
        self.__job = job

    def get_sal(self):
        return self.__sal
    def set_sal(self,sal):
        self.__sal = sal

    def get_job(self):
        return self.__job
    def set_job(self,job):
        self.__job = job

    def toString(self):
        return f"{Person.toString(self)}, Salary: {self.__sal}, Job: {self.__job}"