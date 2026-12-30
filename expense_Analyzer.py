expenses = [500,200,1500,300,100]
result = [40,67,20,53,44]
empty = []

def total(total_total):
    if total_total == []:
        return None

    else:
        total = 0
        for i in total_total:
           total = total + i

        return total
          
print(total(empty))
print(total(expenses))
print(total(result))

def avrg(avrg_avrg):
    if avrg_avrg == []:
           return None 
    else:
        average = total(avrg_avrg) / len(avrg_avrg)
        return average

print(avrg(empty))
print(avrg(expenses))
print(avrg(result))

def find_max(numbers):
    if numbers == []:
        return None

    else:
        sort = numbers.sort()
        length = len(numbers) - 1
        return (numbers[length])

print(find_max(empty))
print(find_max(expenses))
print(find_max(result))

def count_expense(expense, limit = 1000):
    count = 0
    for i in expense:
        if i > limit:
            count += 1
            
    return count

# print(find_max(empty))
# print(count_expense(expenses, int(input("Enter the limit: "))))
print(find_max(result))

def total_limit(expense, limit = 1000):
    numbers = 0
    for i in expense:
        if i <= limit:
            numbers += i

    return numbers

print(total_limit(expenses))

def above_average(*expenses):
    average = avrg(expenses)
    total = 0
    for i in expenses:
        if i > average:
            total += 1

    return total

print(above_average(100,200,4322,3204,5440))