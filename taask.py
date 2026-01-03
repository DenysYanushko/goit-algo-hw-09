COINS = [50, 25, 10, 5, 2, 1]


def find_coins_greedy(amount):
    result = {}
    for coin in COINS:
        count = amount // coin
        if count > 0:
            result[coin] = count
            amount -= coin * count
    return result


def find_min_coins(amount):
    max_value = amount + 1
    dp = [max_value] * (amount + 1)
    dp[0] = 0

    used_coins = [0] * (amount + 1)

    for coin in COINS:
        for i in range(coin, amount + 1):
            if dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
                used_coins[i] = coin

    result = {}
    current = amount
    while current > 0:
        coin = used_coins[current]
        result[coin] = result.get(coin, 0) + 1
        current -= coin

    return result


if __name__ == "__main__":
    amount = 113

    print("Greedy:", find_coins_greedy(amount))
    print("Dynamic Programming:", find_min_coins(amount))
