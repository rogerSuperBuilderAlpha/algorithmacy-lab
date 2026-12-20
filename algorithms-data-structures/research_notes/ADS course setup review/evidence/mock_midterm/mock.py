import random, string, sys, tracemalloc, gc

# ---------- solutions (as they will appear in feedback) ----------
def firstUniqChar(s: str) -> int:
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1

def lengthOfLongestSubstring(s: str) -> int:
    last = {}            # char -> last index seen
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right - left + 1)
    return best

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeTwoLists(list1, list2):
    dummy = tail = ListNode()
    while list1 and list2:
        if list1.val <= list2.val:
            tail.next, list1 = list1, list1.next
        else:
            tail.next, list2 = list2, list2.next
        tail = tail.next
    tail.next = list1 or list2
    return dummy.next

def search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:            # left half is sorted
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:                                # right half is sorted
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1

# ---------- brute-force references ----------
def bf387(s):
    for i,c in enumerate(s):
        if s.count(c)==1: return i
    return -1
def bf3(s):
    b=0
    for i in range(len(s)):
        for j in range(i,len(s)):
            if len(set(s[i:j+1]))==j-i+1: b=max(b,j-i+1)
    return b
def build(v):
    h=None
    for x in reversed(v): h=ListNode(x,h)
    return h
def tolist(h):
    o=[]
    while h: o.append(h.val); h=h.next
    return o

random.seed(1)
# LeetCode examples
assert firstUniqChar("leetcode")==0 and firstUniqChar("loveleetcode")==2 and firstUniqChar("aabb")==-1
assert lengthOfLongestSubstring("abcabcbb")==3 and lengthOfLongestSubstring("bbbbb")==1 and lengthOfLongestSubstring("pwwkew")==3 and lengthOfLongestSubstring("")==0
assert tolist(mergeTwoLists(build([1,2,4]),build([1,3,4])))==[1,1,2,3,4,4]
assert tolist(mergeTwoLists(None,None))==[] and tolist(mergeTwoLists(None,build([0])))==[0]
assert search([4,5,6,7,0,1,2],0)==4 and search([4,5,6,7,0,1,2],3)==-1 and search([1],0)==-1
n387=n3=n21=n33=0
printable=string.ascii_letters+string.digits+string.punctuation+' '
for _ in range(3000):
    s=''.join(random.choice('abcde'[:random.randint(1,5)]) for _ in range(random.randint(1,30)))
    assert firstUniqChar(s)==bf387(s); n387+=1
    t=''.join(random.choice(printable[:random.randint(1,95)]) for _ in range(random.randint(0,40)))
    assert lengthOfLongestSubstring(t)==bf3(t); n3+=1
    a=sorted(random.randint(-100,100) for _ in range(random.randint(0,20))); b=sorted(random.randint(-100,100) for _ in range(random.randint(0,20)))
    assert tolist(mergeTwoLists(build(a),build(b)))==sorted(a+b); n21+=1
    k=random.randint(1,40); base=sorted(random.sample(range(-10000,10001),k)); r=random.randint(0,k-1); arr=base[r:]+base[:r]
    tgt=random.choice(arr+[random.randint(-10001,10001)])
    exp=arr.index(tgt) if tgt in arr else -1
    assert search(arr,tgt)==exp; n33+=1
print(f"correctness: examples pass; random vs brute force: #387 {n387}, #3 {n3}, #21 {n21}, #33 {n33} all pass")

# ---------- memory at n = 100,000 ----------
def measure(make, call):
    gc.collect(); tracemalloc.start()
    x=make(); inp=tracemalloc.get_traced_memory()[0]
    tracemalloc.reset_peak(); before=tracemalloc.get_traced_memory()[0]
    res=call(x); cur,peak=tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return inp, peak-before, res
N=100_000
KB=1024
inp,aux,_=measure(lambda: ''.join(random.choice(string.ascii_lowercase) for _ in range(N)), firstUniqChar)
print(f"#387 input {inp/KB:.1f} KB, aux peak {aux} B; getsizeof str {sys.getsizeof('a'*N)} B; dict26 {sys.getsizeof({c:100000 for c in string.ascii_lowercase})} B")
inp,aux,_=measure(lambda: ''.join(random.choice(printable) for _ in range(N)), lengthOfLongestSubstring)
print(f"#3 input {inp/KB:.1f} KB, aux peak {aux} B; dict95 {sys.getsizeof({c:100000 for c in printable})} B")
inp,aux,res=measure(lambda: (build(sorted(random.randint(-100,100) for _ in range(N//2))), build(sorted(random.randint(-100,100) for _ in range(N//2)))), lambda p: mergeTwoLists(*p))
print(f"#21 input (n=100,000 nodes total) {inp/KB:.1f} KB = {inp/N:.0f} B/node, aux peak {aux} B")
inp,aux,_=measure(lambda: (lambda b,r: b[r:]+b[:r])(list(range(1000, 1000+2*N, 2)), 37_000), lambda a: search(a, 1001))
print(f"#33 input (100,000 distinct ints > 256) {inp/KB:.1f} KB, aux peak {aux} B; list getsizeof {sys.getsizeof([0]*N)} B")
