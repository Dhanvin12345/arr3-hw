def stock_profit(prices):
    profit = 0
    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]
    return profit

def tallest_bars(arr):
    n = len(arr)
    left = [0] * n
    right = [0] * n
    left[0] = arr[0]
    for i in range(1, n):
        left[i] = max(left[i - 1], arr[i])
    right[n - 1] = arr[n - 1]
    for i in range(n - 2, -1, -1):
        right[i] = max(right[i + 1], arr[i])
    return left, right

def trapped_rainwater(arr):
    left, right = tallest_bars(arr)
    water = 0
    for i in range(len(arr)):
        water += min(left[i], right[i]) - arr[i]
    return water

prices = [7, 1, 5, 3, 6, 4]
heights = [3, 0, 2, 0, 4]

print("Stock Prices:", prices)
print("Maximum Stock Profit:", stock_profit(prices))

print("\nBar Heights:", heights)

left, right = tallest_bars(heights)

print("Left Tallest Bars:", left)
print("Right Tallest Bars:", right)

print("Trapped Rainwater:", trapped_rainwater(heights))