class Solution:
    def maxProduct(n):
            intl = []
            for x in str(n):
                intl.append(int(x))
            high = 0
            shigh = 0
            hidx = 0

            idx = 0

            for val in intl:
              
                if val > high:
                    hidx = idx
                    high = val
                idx += 1

            intl.pop(hidx)

            idx = 0
            print(intl)
        

            for val in intl:

                print(val)
                print(shigh)
                if val > shigh:

                    shigh = val
            print(high)
            print(shigh)
            return high*shigh
    maxProduct(2736)
    
