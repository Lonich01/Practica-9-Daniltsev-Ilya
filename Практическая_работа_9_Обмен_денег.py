def to_real(value, unlucky):
    cnt = 0
    for u in unlucky:
        if u <= value:
            cnt += 1
    return value - cnt


def to_displayed(real, unlucky):
    if real == 0:
        return 0
    val = real
    while True:
        cnt = 0
        for u in unlucky:
            if u <= val:
                cnt += 1
        new_val = real + cnt
        if new_val == val:
            return val
        val = new_val


def read_line(prompt):
    print(prompt)
    try:
        return list(map(int, input().split()))
    except EOFError:
        return []


def main():
    first = read_line("Введите N_исх и соотношения между единицами (C1 C2 ...):")
    if len(first) < 1:
        return
    n_src = first[0]
    ratios_src = first[1:]

    second = read_line("Введите K_исх и несчастливые числа исходной страны:")
    unlucky_src = second[1:]

    third = read_line("Введите N_кон и соотношения между единицами (D1 D2 ...):")
    if len(third) < 1:
        return
    n_dst = third[0]
    ratios_dst = third[1:]

    fourth = read_line("Введите K_кон и несчастливые числа конечной страны:")
    unlucky_dst = fourth[1:]

    amounts = read_line("Введите сумму в исходной системе (%d чисел):" % n_src)
    if len(amounts) < n_src:
        return

    total = 0
    weight = 1
    for i in range(n_src - 1, -1, -1):
        total += to_real(amounts[i], unlucky_src) * weight
        if i > 0:
            weight *= ratios_src[i - 1]

    result = [0] * n_dst
    rest = total
    for p in range(n_dst - 1, 0, -1):
        result[p] = rest % ratios_dst[p - 1]
        rest //= ratios_dst[p - 1]
    result[0] = rest

    print("Ответ:")
    print(" ".join(str(to_displayed(v, unlucky_dst)) for v in result))


if __name__ == "__main__":
    main()
