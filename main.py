def data():
    people = []
    while True:


        name = input('enter name: \n enter 0 when finish')
        if name == '0':
            break
        people.append(name)

    print(people)

    return people

def expense(people):
    ex = []

    while True:
        among = []
        name = input('\n (when finish put 0) who paid?: ')
        if name == '0':
            break
        if name not in people:
            print('name not in group, try again')
            continue
        value = int(input('how much?: '))
        while True:
            temp = input('enter who to split among: ')
            if temp == '0':
                break
            if temp not in people:
                print('name not in group, try again')
                continue
            among.append(temp)
        ex.append({'paid by': name, 'amount': value, 'among': among})
    print(ex)
    return ex

def calcBalances(people , ex  ):
    balance = {}
    for person in people:
        balance[person] = 0
    print(balance)

    for entry in ex:
        payer = entry['paid by']
        amount = float(entry['amount'])
        among = entry['among']

        if payer in balance:
            split = amount/len(among)
            balance[payer] += amount
            for person in among:
                balance[person] -= split
    print('this is balance:',balance)
    return balance




def minTransactions(balance):
    creditors = {}
    debtors = {}
    for person , amount in balance.items():
        if amount > 0:
            creditors[person] = amount
        elif amount < 0:
            debtors[person] = amount

    creditors = sorted( creditors.items() , key= lambda item: item[1] , reverse=True)
    debtors = sorted(debtors.items(), key= lambda item:item[1] )
    print('this credit',creditors)
    print('this debters',debtors)

    result = []

    while creditors and debtors:
        c_name , c_amount = creditors[0]
        d_name , d_amount = debtors[0]
        transfer = min(c_amount , abs(d_amount))

        c_amount -= transfer
        d_amount += transfer

        result.append({'from ': d_name , 'to ' : c_name , 'amount' : transfer })
        creditors[0] = (c_name , c_amount)
        debtors[0] = (d_name , d_amount)

        if c_amount == 0:
            creditors.pop(0)

        if d_amount == 0:
            debtors.pop(0)
    print(result)
    return result








def main():
    print("Program started!")

    people = data()
    ex = expense(people)
    bal = calcBalances(people, ex)
    minTransactions(bal)

if __name__ == "__main__":
    main()






