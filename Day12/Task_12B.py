def is_prime(num):
    if num == 2:
        return True
    if num == 1:
        return False

    for i in range(2, num): # 2 to 6
        if num % i == 0: # none of number (from 2 to 6) can divide 7
            return False

    return True


print(is_prime(7))
