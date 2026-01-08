def largestRectangleArea(heights):
    """
    Find the largest rectangle area in histogram using stack-based approach.
    
    Args:
        heights: List[int] - Array of bar heights
        
    Returns:
        int - Area of largest rectangle
    """
    stack = []
    max_area = 0
    i = 0
    n = len(heights)
    
    while i < n:
        # If stack is empty or current height is greater than stack top
        if not stack or heights[stack[-1]] <= heights[i]:
            stack.append(i)
            i += 1
        else:
            # Calculate area with current stack top as height
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            area = height * width
            max_area = max(max_area, area)
    
    # Process remaining bars in stack
    while stack:
        height = heights[stack.pop()]
        width = i if not stack else i - stack[-1] - 1
        area = height * width
        max_area = max(max_area, area)
    
    return max_area

def visualizeHistogram(heights):
    """
    Visualize the histogram for better understanding.
    """
    if not heights:
        print("Empty histogram")
        return
    
    max_height = max(heights)
    
    for level in range(max_height, 0, -1):
        line = ""
        for height in heights:
            if height >= level:
                line += "█ "
            else:
                line += "  "
        print(line)
    
    # Print the heights
    print("-" * (len(heights) * 2))
    for height in heights:
        print(f"{height} ", end="")
    print()

# Test cases
if __name__ == "__main__":
    print("=== Largest Rectangle in Histogram ===\n")
    
    # Test case 1
    heights1 = [2, 1, 5, 6, 2, 3]
    print(f"Test Case 1:")
    print(f"Input: {heights1}")
    print("Visualization:")
    visualizeHistogram(heights1)
    result1 = largestRectangleArea(heights1)
    print(f"Output: {result1}")
    print(f"Expected: 10")
    print(f"✓ Pass" if result1 == 10 else "✗ Fail")
    print()
    
    # Test case 2
    heights2 = [2, 4]
    print(f"Test Case 2:")
    print(f"Input: {heights2}")
    print("Visualization:")
    visualizeHistogram(heights2)
    result2 = largestRectangleArea(heights2)
    print(f"Output: {result2}")
    print(f"Expected: 4")
    print(f"✓ Pass" if result2 == 4 else "✗ Fail")
    print()
    
    # Test case 3
    heights3 = [1, 2, 3, 4, 5]
    print(f"Test Case 3:")
    print(f"Input: {heights3}")
    print("Visualization:")
    visualizeHistogram(heights3)
    result3 = largestRectangleArea(heights3)
    print(f"Output: {result3}")
    print(f"Expected: 9")
    print(f"✓ Pass" if result3 == 9 else "✗ Fail")
    print()
    
    # Test case 4 - Edge case
    heights4 = [1]
    print(f"Test Case 4 (Edge Case):")
    print(f"Input: {heights4}")
    print("Visualization:")
    visualizeHistogram(heights4)
    result4 = largestRectangleArea(heights4)
    print(f"Output: {result4}")
    print(f"Expected: 1")
    print(f"✓ Pass" if result4 == 1 else "✗ Fail")
    print()
    
    # Test case 5 - All same heights
    heights5 = [3, 3, 3, 3]
    print(f"Test Case 5 (All Same Heights):")
    print(f"Input: {heights5}")
    print("Visualization:")
    visualizeHistogram(heights5)
    result5 = largestRectangleArea(heights5)
    print(f"Output: {result5}")
    print(f"Expected: 12")
    print(f"✓ Pass" if result5 == 12 else "✗ Fail")
    print()
    
    print("=== Algorithm Analysis ===")
    print("Time Complexity: O(n)")
    print("Space Complexity: O(n)")
    print("Where n is the number of bars in the histogram.")
