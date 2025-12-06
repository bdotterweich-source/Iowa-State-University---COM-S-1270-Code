def shippingCost(weight):
    if weight <=2:
        total = 10
    else:
        total = 10 + 8 *(weight-2)
        if total > 25:
            total = 25
    return total

def main():
    weight = int(input("enter weight in KG: "))
    cost = shippingCost(weight)
    print(cost)



if __name__ == "__main__pytho":
    main()