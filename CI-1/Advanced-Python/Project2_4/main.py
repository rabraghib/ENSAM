from com.order import Order
from com.person import Person

person1 = Person(1, "Ahmed", "Casablanca")
person2 = Person(2, "Khadija", "Rabat")
person3 = Person(3, "Ahmed", "NYC")

Order(1, "2024-01-01", 1000.0).set_client(person1)
Order(2, "2024-02-02", 2000.0).set_client(person1)
Order(3, "2024-03-03", 17000.0).set_client(person2)
Order(4, "2024-04-04", 20000.0).set_client(person2)
Order(5, "2024-05-05", 15000.0).set_client(person3)
Order(6, "2024-06-06", 11000.0).set_client(person3)
Order(7, "2024-07-07", 18000.0).set_client(person3)
Order(8, "2024-08-08", 8000.0).set_client(person1)
Order(9, "2024-09-09", 5000.0).set_client(person1)
Order(10, "2024-10-10", 2000.0).set_client(person1)
Order(11, "2024-11-11", 1000.0).set_client(person1)

print(person1.toString())
print("-"*10)
print(person2.toString())
print("-"*10)
print(person3.toString())
