# Count all Digits of a Number
class Digits:
    def __init__(self, num):
        self.num = num

    def count_digits(self):

        count = 0

        while (self.num > 0):

            self.num = self.num // 10
            count += 1

        print(count)


n = Digits(11111)
n.count_digits()
