#exersice1:
def h1(x):
    return x # returns the key itself

def h2(x, size):
    return x % size# x mod size - modular hash 


#this insert function deals with collision using the linear probing disvussed int he class
def insert(table, key, initial_index, size):
    index = initial_index % size

    for _ in range(size):          # try at most 'size' slots
        if table[index] is None:   # if free slot found
            table[index] = key
            return index
        index = (index + 1) % size # collision move to next slot

    return "TABLE FULL"            # return this message when every slot is occupied




# Exersice2: 
def main():
    # different sizes: we should test below lists with different sizes
    sizes = [32, 20, 16, 10, 5]

    input_sets = [
        [3, 7, 12, 18, 25, 30],   # list
        [10, 20, 30, 40, 50],      # list
        [5, 5, 5, 5, 5, 5],        # list with all duplicates)
    ]

    for inputs in input_sets:
        print("=" * 75)
        print(f"  INPUT LIST: {inputs}")
        print("=" * 75)

        for size in sizes:
            print(f"\n SIZE = {size}")

            #storeing results in hash table as an array
            table_h1 = [None] * size
            table_h2 = [None] * size

            #Printing the positions of each input value for both h1 and h2 
            print(f"  {'x':>4} | {'h1(x)':>6} | {'h1 slot':>8} | {'h2(x)':>6} | {'h2 slot':>8}") #For This two lines I used AI, because i don't know how to print as a table neatly
            print(f"  {'-'*4}-+-{'-'*6}-+-{'-'*8}-+-{'-'*6}-+-{'-'*8}")

            for x in inputs:
                
                ideal_h1 = h1(x) # it show where h1 wants to put value
                final_h1 = insert(table_h1, x, ideal_h1, size)# where it actually will be stored after probing

                
                ideal_h2 = h2(x, size)# it show where h2 wants to put value
                final_h2 = insert(table_h2, x, ideal_h2, size)# final location

                print(f"  {x:>4} | {ideal_h1:>6} | {str(final_h1):>8} | {ideal_h2:>6} | {str(final_h2):>8}")

    print("\n" + "=" * 75)
    print("  Done.")
    print("=" * 75)


if __name__ == "__main__":
    main()