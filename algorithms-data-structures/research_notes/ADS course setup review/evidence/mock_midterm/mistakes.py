import sys
def search_lt(nums, target):            # same as solution but '<' in the sorted-half test
    lo, hi = 0, len(nums)-1
    while lo <= hi:
        mid=(lo+hi)//2
        if nums[mid]==target: return mid
        if nums[lo] < nums[mid]:
            if nums[lo] <= target < nums[mid]: hi=mid-1
            else: lo=mid+1
        else:
            if nums[mid] < target <= nums[hi]: lo=mid+1
            else: hi=mid-1
    return -1
print("'<' variant on [3,1], target 1 ->", search_lt([3,1],1), "(correct 1)")
print("'<' variant on [3,1], target 3 ->", search_lt([3,1],3), "(correct 0)")
def search_no_guard(s):                  # #3 without last[ch] >= left check
    last={}; left=best=0
    for r,ch in enumerate(s):
        if ch in last: left=last[ch]+1
        last[ch]=r; best=max(best,r-left+1)
    return best
print("#3 without guard on 'abba' ->", search_no_guard("abba"), "(correct 2)")
class N:
    def __init__(s,v,n=None): s.val=v; s.next=n
def rec(a,b):
    if not a or not b: return a or b
    if a.val<=b.val: a.next=rec(a.next,b); return a
    b.next=rec(a,b.next); return b
h=None
for i in range(2000,0,-1): h=N(i,h)
try: rec(h,None if False else N(10**9)); print("recursive merge 2,000 nodes: ok")
except RecursionError: print("recursive merge 2,000 nodes: RecursionError; limit", sys.getrecursionlimit())
