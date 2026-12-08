def interpolation_search(arr,x,n):
    low=0
    high=n-1

    while low<=high and x>=arr[low] and x <=arr[high]:
        pos=low+int(((x-arr[low])*float(high-low)/(arr[high]-arr[low])))
        if arr[pos]==x:
            return pos
        if arr[pos]<x:
            low=pos+1
        else:
            high=pos-1
    return -1

arr=[10,20,30,40,50,60,70,80]
x=60
n=len(arr)
result=interpolation_search(arr,x,n)
if result != -1:
    print("Element Found : ",result)
else:
    print("Element not found . ")

# def interpolation(arr,n,x):
#     low=0
#     high=n-1
#     while low<=high and x >= arr[low] and x <= arr[high]:
#         pos=low+int((((arr[high]-arr[low]))*(x-arr[low])/float(high-low)))
#         if arr[pos]==x:
#             return pos
#         if arr[pos]<x:
#             low=pos+1
#         else:
#             high=pos-1
#     return -1

# arr=[10,20,30,40,50]
# n=len(arr)
# x=30
# result=interpolation(arr,n,x)
# if result != -1:
#     print("Element found at index:", result)
# else:
#     print("Element not found in the array.")




