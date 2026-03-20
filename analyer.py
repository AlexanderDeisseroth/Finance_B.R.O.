import json

from massive import RESTClient

client = RESTClient("6ZLarv3qG68H2yJJKjFA7JW4E6mN_I1p")



ticker_counter = {}

with open("most-recent-minute.txt", "r") as f:
    f.readline()  # Read and discard the first line
    second_line = f.readline().replace("'", '"')
    second_line = second_line[54850:]
    second_line = second_line[54947:]
    second_line = second_line[54969:]
    second_line = second_line[55059:]
    second_line = second_line[55186:]
    second_line = second_line[55282:]
    second_line = second_line[55282:]
    second_line = second_line[55407:]
    second_line = second_line[55408:]

    ticker_counter = json.loads(second_line)


full_data_repr = []

for i in ticker_counter.keys():
    if ticker_counter[i] >= 31:
        full_data_repr.append(i)

print(full_data_repr)
print(len(full_data_repr))
