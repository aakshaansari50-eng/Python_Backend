class DeliveryPartner:

    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def assign_order(self):
        print("Order assigned to", self.name)


class SeniorPartner(DeliveryPartner):

    def __init__(self, name, phone, score):
        super().__init__(name, phone)
        self.score = score

    def assign_order(self):
        print("Order assigned to", self.name)
        print("Performance Score:", self.score)

        f = open("score.txt", "a")
        f.write(str(self.score) + "\n")
        f.close()


p1 = DeliveryPartner("Akash", "9876543210")
p2 = SeniorPartner("Rahul", "9876543211", 95)

p1.assign_order()
p2.assign_order()