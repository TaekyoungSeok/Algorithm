def thueMorse(idx):
    if idx == 0:
        return 0

    if idx == 1:
        return 1

    if idx % 2 == 0:
        return thueMorse(idx // 2)

    else:
        return 1 - thueMorse(idx // 2)

if __name__ == "__main__":
    idx = 10

    print("인덱스:", idx)
    print("투에-모스 값:", thueMorse(idx))