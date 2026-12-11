def square_root_bisection(num, error_margin = 0.01, max_interations = 13):
    if num < 0:
        raise ValueError('Square root of negative number is not defined in real numbers')

    elif num == 0 or num == 1:
        print(f'The square root of {num} is {num}')
        return num

    low = 0
    high = max(1, num)
    interations = 0

    while max_interations > interations:
        interations += 1

        mid = (low + high) / 2
        if mid**2 == num or (high - low) <= error_margin:
            print(f'The square root of {num} is approximately {mid}')
            return mid
        elif mid**2 > num:
            high = mid
        else:
            low = mid
    print(f'Failed to converge within {max_interations} iterations')
    return None

print(square_root_bisection(0.001, 1e-7, 50))