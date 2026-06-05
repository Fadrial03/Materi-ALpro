my_List = [10, 1, 8, 3, 5]

print("List awal:", my_List)

my_List[0], my_List[4] = my_List[4], my_List[0]
my_List[1], my_List[3] = my_List[3], my_List[1]

print("Setelah tukar:", my_List)

length = len(my_List)

for i in range(2, length // 2):
    my_List[i], my_List[length - i - 1] = my_List[length - i - 1], my_List[i]

print("Hasil akhir:", my_List)