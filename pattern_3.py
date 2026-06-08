#    *
#  * * *
#* * * * *

rows=3
for i in range(1, rows+1):
    spaces = ' ' * (2 * (rows - i))
    stars = ('* ' * (2 * i - 1)).rstrip()
    print(spaces + stars)
