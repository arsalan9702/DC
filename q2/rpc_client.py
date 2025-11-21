import xmlrpc.client

proxy = xmlrpc.client.ServerProxy('http://localhost:8000/')

result_add = proxy.add(15, 7)
print(f"15 + 7 = {result_add}")

unsorted_list = [4, 5, 0, 3, 8]
result_sort = proxy.sort_list(unsorted_list)
print(f"{unsorted_list} -> {result_sort}")