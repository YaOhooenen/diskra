import math
from collections import Counter

def changetext(s):
    s = s.lower()
    
    table = str.maketrans('','','!?.-,;:()\'\" ')
    s = s.translate(table)
    return s

def countLetters(s):
    table = str.maketrans('','','0123456789')
    s = s.translate(table)
    count1 = 0
    count2 = 0
    i=0
    while i<len(s):
        if i<len(s) - 1 and s[i] == s[i+1]:
            count2+=1
            i+=2
        else:
            count1+=1
            i+=1
    return count1, count2

def entrophy(s):
    counter1 = Counter(s)
    p1 = 0.0
    p2 = 0.0
    h1 = 0.0
    h2 = 0.0
    for value in counter1.values():
        p1 = value/len(s)
        if p1 > 0:
            h1 -= p1 * math.log2(p1)
    
    double_count = []
    for i in range(len(s)-1):
        double_count.append(s[i]+s[i+1])
    counter2 = Counter(double_count)
    for value in counter2.values():
        p2 = value/len(double_count)
        if p2 > 0:
            h2 -= p2 * math.log2(p2)
    return h1, h2

def redundancy(s):
    h=0.0
    set_s = set(s)
    l = math.ceil(math.log2(len(set_s)))
    counter = Counter(s)
    for value in counter.values():
        p = value/len(s)
        if p>0:
            h -= p * math.log2(p)
    r = l - h
    return r

def deleteMax20(s):
    counter = Counter(s)
    sortedLetters = sorted(counter.items(), key=lambda x: x[1], reverse=True) #sorted(x,y,z) в x поочередно будут записаны все пары ключ-значение из counter.items()
    perc = max(1, int(len(sortedLetters)*0.2))
    deletedLetters = [char for char, count in sortedLetters[:perc]]
    table = str.maketrans('','',''.join(deletedLetters))
    s=s.translate(table)
    return entrophy(s)[0]

def deleteMin20(s):
    counter = Counter(s)
    sortedLetters = sorted(counter.items(), key = lambda x: x[1])
    perc = max(1, int(len(sortedLetters)*0.2))
    deletedLetters = [char for char, count in sortedLetters[:perc]]
    table = str.maketrans('','',''.join(deletedLetters))
    s = s.translate(table)
    return entrophy(s)[0]

s = 'ааааааааааааааааааааб' #1 подпункт
s=changetext(s) #2 подпункт
count1,count2 = countLetters(s) #3 подпункт
print(f"Одиночные буквы - {count1}, двойные буквы - {count2}") #3 подпункт
h1,h2 = entrophy(s)
print(f'Энтропия приходящаяся на одну букву - {h1}\nЭнтропия приходящаяся на одно двухбуквенное сочетание - {h2}')
r = redundancy(s) #почему нужно находить длину кода?
print(f'Избыточность: {r}')
deleteMax = deleteMax20(s)
print(f'Энтропия после удаления 20% самых частых букв: {deleteMax}. Изменилась на {h1-deleteMax}')
deleteMin = deleteMin20(s)
print(f'Энтропия после удаления 20% самых редких букв: {deleteMin}. Изменилась на {h1-deleteMin}')
