my_list =[]
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)

my_list.insert(1,15)
print(my_list)
list2 = [50,60,70]
my_list.extend(list2)
print(my_list)

new_list = my_list[0:7]
print(new_list)

sorted_list = sorted(new_list)
print(sorted_list)

index_of_30 = sorted_list.index(30)
print(index_of_30)