import requests

currency_lst = ["eur","usd","gbp"]

def get_cur_1():
    while True:
        cur_1 = input("Type the currency you want to convert 'EUR,USD,GBP: ")
        if cur_1.lower() not in currency_lst:
            print("Please type one of the presented options!")
            continue
        else:
            return cur_1.upper()
        
def get_cur_2():
    while True:
        cur_2 = input("Type the currency you want to convert to 'EUR,USD,GBP: ")
        if cur_2.lower() not in currency_lst:
            print("Please type one of the presented options!")
            continue
        else:
            return cur_2.upper()

def pair_request(cur_1,cur_2):
    pair_url = f"https://api.frankfurter.dev/v1/latest?base={cur_1}&symbols={cur_2}"
    response = requests.get(pair_url)
    data = response.json()
    return data

def main():
    cur_1 = get_cur_1()
    cur_2 = get_cur_2()
    data = pair_request(cur_1=cur_1,cur_2=cur_2)

    while True:
        amount = input(f"Type the amount of {cur_1} you want to convert to {cur_2}: ")
        try:
            amount_int = int(amount)
            break
        except:
            print("Type a valid amount number!")
    
    rates = data.get("rates")
    conv_rate = rates.get(cur_2)

    new_value = amount_int * conv_rate

    print(f"{amount_int}{cur_1} is equal to {new_value}{cur_2} right now!")

main()