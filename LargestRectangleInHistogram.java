import java.util.*;

public class LargestRectangleInHistogram {
    
    /**
     * Find the largest rectangle area in histogram using stack-based approach.
     * 
     * @param heights Array of bar heights
     * @return Area of largest rectangle
     */
    public static int largestRectangleArea(int[] heights) {
        Stack<Integer> stack = new Stack<>();
        int maxArea = 0;
        int i = 0;
        int n = heights.length;
        
        while (i < n) {
            // If stack is empty or current height is greater than stack top
            if (stack.isEmpty() || heights[stack.peek()] <= heights[i]) {
                stack.push(i);
                i++;
            } else {
                // Calculate area with current stack top as height
                int height = heights[stack.pop()];
                int width = stack.isEmpty() ? i : i - stack.peek() - 1;
                int area = height * width;
                maxArea = Math.max(maxArea, area);
            }
        }
        
        // Process remaining bars in stack
        while (!stack.isEmpty()) {
            int height = heights[stack.pop()];
            int width = stack.isEmpty() ? i : i - stack.peek() - 1;
            int area = height * width;
            maxArea = Math.max(maxArea, area);
        }
        
        return maxArea;
    }
    
    /**
     * Visualize the histogram for better understanding.
     */
    public static void visualizeHistogram(int[] heights) {
        if (heights.length == 0) {
            System.out.println("Empty histogram");
            return;
        }
        
        int maxHeight = Arrays.stream(heights).max().getAsInt();
        
        for (int level = maxHeight; level > 0; level--) {
            StringBuilder line = new StringBuilder();
            for (int height : heights) {
                if (height >= level) {
                    line.append("█ ");
                } else {
                    line.append("  ");
                }
            }
            System.out.println(line.toString());
        }
        
        // Print the heights
        System.out.println("-".repeat(heights.length * 2));
        for (int height : heights) {
            System.out.print(height + " ");
        }
        System.out.println();
    }
    
    public static void main(String[] args) {
        System.out.println("=== Largest Rectangle in Histogram ===\n");
        
        // Test case 1
        int[] heights1 = {2, 1, 5, 6, 2, 3};
        System.out.println("Test Case 1:");
        System.out.println("Input: " + Arrays.toString(heights1));
        System.out.println("Visualization:");
        visualizeHistogram(heights1);
        int result1 = largestRectangleArea(heights1);
        System.out.println("Output: " + result1);
        System.out.println("Expected: 10");
        System.out.println(result1 == 10 ? "✓ Pass" : "✗ Fail");
        System.out.println();
        
        // Test case 2
        int[] heights2 = {2, 4};
        System.out.println("Test Case 2:");
        System.out.println("Input: " + Arrays.toString(heights2));
        System.out.println("Visualization:");
        visualizeHistogram(heights2);
        int result2 = largestRectangleArea(heights2);
        System.out.println("Output: " + result2);
        System.out.println("Expected: 4");
        System.out.println(result2 == 4 ? "✓ Pass" : "✗ Fail");
        System.out.println();
        
        // Test case 3
        int[] heights3 = {1, 2, 3, 4, 5};
        System.out.println("Test Case 3:");
        System.out.println("Input: " + Arrays.toString(heights3));
        System.out.println("Visualization:");
        visualizeHistogram(heights3);
        int result3 = largestRectangleArea(heights3);
        System.out.println("Output: " + result3);
        System.out.println("Expected: 9");
        System.out.println(result3 == 9 ? "✓ Pass" : "✗ Fail");
        System.out.println();
        
        // Test case 4 - Edge case
        int[] heights4 = {1};
        System.out.println("Test Case 4 (Edge Case):");
        System.out.println("Input: " + Arrays.toString(heights4));
        System.out.println("Visualization:");
        visualizeHistogram(heights4);
        int result4 = largestRectangleArea(heights4);
        System.out.println("Output: " + result4);
        System.out.println("Expected: 1");
        System.out.println(result4 == 1 ? "✓ Pass" : "✗ Fail");
        System.out.println();
        
        // Test case 5 - All same heights
        int[] heights5 = {3, 3, 3, 3};
        System.out.println("Test Case 5 (All Same Heights):");
        System.out.println("Input: " + Arrays.toString(heights5));
        System.out.println("Visualization:");
        visualizeHistogram(heights5);
        int result5 = largestRectangleArea(heights5);
        System.out.println("Output: " + result5);
        System.out.println("Expected: 12");
        System.out.println(result5 == 12 ? "✓ Pass" : "✗ Fail");
        System.out.println();
        
        System.out.println("=== Algorithm Analysis ===");
        System.out.println("Time Complexity: O(n)");
        System.out.println("Space Complexity: O(n)");
        System.out.println("Where n is the number of bars in the histogram.");
    }
}

