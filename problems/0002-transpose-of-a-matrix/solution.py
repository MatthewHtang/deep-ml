def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # Your code here

    # 1. First initialize final_matrix
    # 2. Outer loop iterating the column
    # 3. row matrix to append
    
    final_matrix = []
    for i in range (len(a[0])):
        row_matrix = []
        for j in range (len(a)):
            row_matrix.append(a[j][i])
        final_matrix.append(row_matrix)
    return final_matrix


        
    