import math

def sums(seq):
    result = []
    runnig_sum = 0
    
    for i in range(len(seq)):
        runnig_sum = runnig_sum + seq[i]
        result.append(runnig_sum)
    
    return result


print(sums([1, 2, 3]))     
print(sums([]))            
print(sums([10]))
