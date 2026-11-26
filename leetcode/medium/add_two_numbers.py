class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def listLen(source: ListNode):
    # Considering None listNode as an empty list and returing 0 

    if source is None:
        return 0
    
    list_length = 0

    # Calculating the length of the list
    while source is not None:
        list_length += 1
        source = source.next

    return list_length

def addLen(source, how_many):
    if how_many < 0 or source == None:
        return
    for i in range(how_many):
        tmp = ListNode()
        source.next = tmp
        source = tmp

def lenEqual(nodes):
    lens = []

    for i in range(len(nodes)):
        lens.append(listLen(nodes[i]))

    max_len = max(lens)
    for i in range(len(nodes)):
        addLen(nodes[i], max_len - lens[i])
    
head1 = ListNode()
head2 = ListNode()
addLen(head1, 10)
addLen(head2, 3)

print(listLen(head1), listLen(head2)) # prints 11, 4
lenEqual([head1, head2])
print(listLen(head1), listLen(head2)) # prints 11, 8

