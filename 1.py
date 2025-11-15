def alpha_beta(node, depth, alpha, beta, maximizingPlayer, tree):
    # If we've reached max depth or node is a leaf (not a list of children), return its value
    if depth == 0 or node not in tree or not isinstance(tree[node], list):
        return tree.get(node, 0)

    if maximizingPlayer:
        maxEval = float('-inf')
        for child in tree[node]:
            val = alpha_beta(child, depth - 1, alpha, beta, False, tree)
            maxEval = max(maxEval, val)
            alpha = max(alpha, val)
            if beta <= alpha:
                break
        return maxEval
    else:
        minEval = float('inf')
        for child in tree[node]:
            val = alpha_beta(child, depth - 1, alpha, beta, True, tree)
            minEval = min(minEval, val)
            beta = min(beta, val)
            if beta <= alpha:
                break
        return minEval


tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': 3,
    'E': 5,
    'F': 6,
    'G': 9
}

value = alpha_beta('A', 2, float('-inf'), float('inf'), True, tree)
print("Optimal value:", value)
