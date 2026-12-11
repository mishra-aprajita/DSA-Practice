def solution(queue, k):
    stack = []

    for i in range(k):
        stack.append(queue.pop(0))

    while stack:
        queue.append(stack.pop())

    for i in range(len(queue) - k):
        queue.append(queue.pop(0))

    return queue