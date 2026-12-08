#Print the following pattern
#         *
#       * * *
#     * * * * *
#    * * * * * * *
#  * * * * * * * * *


for i in range(1, 6):
    print("  " * (5 - i), end="")
    print("* " * (2 * i - 1))