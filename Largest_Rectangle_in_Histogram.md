# Largest Rectangle in Histogram

## Problem Description

Given an array of integers `heights` representing the heights of bars in a histogram, find the area of the largest rectangle that can be formed within the histogram.

**Example:**
```
Input: heights = [2,1,5,6,2,3]
Output: 10

Explanation: The largest rectangle has area = 10 units.
```

## Visual Representation

### ASCII Art Representation
```
    6    6
  5 5    5
  5 5    5
2 2 2  2 2
2 2 2  2 2
1 1 1  1 1
```

### Mermaid Diagram - Histogram Visualization
```mermaid
graph TD
    subgraph "Histogram Bars"
        A[Height: 2] --> A1[2]
        B[Height: 1] --> B1[1]
        C[Height: 5] --> C1[5]
        D[Height: 6] --> D1[6]
        E[Height: 2] --> E1[2]
        F[Height: 3] --> F1[3]
    end
    
    subgraph "Largest Rectangle"
        R[Area = 10<br/>Height = 5<br/>Width = 2]
        C1 -.-> R
        D1 -.-> R
    end
    
    style R fill:#ff9999
    style A1 fill:#e1f5fe
    style B1 fill:#e1f5fe
    style C1 fill:#e1f5fe
    style D1 fill:#e1f5fe
    style E1 fill:#e1f5fe
    style F1 fill:#e1f5fe
```

The largest rectangle has:
- Height: 5
- Width: 2 (from index 2 to 3)
- Area: 5 * 2 = 10

## Algorithm Approach

### 1. Brute Force Approach
- For each bar, find the largest rectangle that can be formed using that bar as the height
- Time Complexity: O(n^2)
- Space Complexity: O(1)

### 2. Stack-Based Approach (Optimal)
- Use a monotonic stack to keep track of bars in ascending order
- For each bar, calculate the area of the largest rectangle ending at that bar
- Time Complexity: O(n)
- Space Complexity: O(n)

### Mermaid Diagram - Algorithm Flow
```mermaid
flowchart TD
    A[Start: heights array] --> B[Initialize stack and maxArea]
    B --> C[i = 0]
    C --> D{i < heights.length?}
    D -->|Yes| E{Stack empty OR heights[stack.top] less than or equal to heights[i]?}
    E -->|Yes| F[Push i onto stack]
    F --> G[i++]
    G --> D
    E -->|No| H[Pop from stack]
    H --> I[Calculate area]
    I --> J[Update maxArea]
    J --> D
    D -->|No| K[Process remaining stack]
    K --> L{Stack empty?}
    L -->|No| M[Pop and calculate area]
    M --> N[Update maxArea]
    N --> L
    L -->|Yes| O[Return maxArea]
    O --> P[End]
    
    style A fill:#e3f2fd
    style O fill:#c8e6c9
    style P fill:#ffcdd2
```

## Pseudo Code

### Mermaid Diagram - Data Structure Visualization
```mermaid
graph TD
    subgraph "Stack Data Structure"
        STACK[Stack Operations<br/>LIFO - Last In First Out]
        STACK --> PUSH[Push: Add to top]
        STACK --> POP[Pop: Remove from top]
        STACK --> PEEK[Peek: View top element]
    end
    
    subgraph "Monotonic Stack Property"
        MS[Monotonic Stack<br/>Maintains ascending order]
        MS --> MS1[When pushing: heights[i] greater than or equal to heights[stack.top]]
        MS --> MS2[When popping: heights[i] less than heights[stack.top]]
    end
    
    subgraph "Area Calculation"
        AC[Area = Height * Width]
        AC --> AC1[Height: heights[popped_index]]
        AC --> AC2[Width: i - stack.top - 1]
    end
    
    style STACK fill:#e3f2fd
    style MS fill:#fff3e0
    style AC fill:#c8e6c9
```

### Stack-Based Algorithm
```
function largestRectangleArea(heights):
    stack = empty stack
    maxArea = 0
    i = 0
    
    while i < heights.length:
        if stack is empty OR heights[stack.top] <= heights[i]:
            push i onto stack
            i = i + 1
        else:
            height = heights[stack.pop]
            width = (stack is empty) ? i : (i - stack.top - 1)
            area = height * width
            maxArea = max(maxArea, area)
    
    while stack is not empty:
        height = heights[stack.pop]
        width = (stack is empty) ? i : (i - stack.top - 1)
        area = height * width
        maxArea = max(maxArea, area)
    
    return maxArea
```

## Implementation

### Python Implementation

```python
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

# Test cases
if __name__ == "__main__":
    # Test case 1
    heights1 = [2, 1, 5, 6, 2, 3]
    print(f"Input: {heights1}")
    print(f"Output: {largestRectangleArea(heights1)}")  # Expected: 10
    
    # Test case 2
    heights2 = [2, 4]
    print(f"\nInput: {heights2}")
    print(f"Output: {largestRectangleArea(heights2)}")  # Expected: 4
    
    # Test case 3
    heights3 = [1, 2, 3, 4, 5]
    print(f"\nInput: {heights3}")
    print(f"Output: {largestRectangleArea(heights3)}")  # Expected: 9
```

### Java Implementation

```java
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
    
    public static void main(String[] args) {
        // Test case 1
        int[] heights1 = {2, 1, 5, 6, 2, 3};
        System.out.println("Input: " + Arrays.toString(heights1));
        System.out.println("Output: " + largestRectangleArea(heights1)); // Expected: 10
        
        // Test case 2
        int[] heights2 = {2, 4};
        System.out.println("\nInput: " + Arrays.toString(heights2));
        System.out.println("Output: " + largestRectangleArea(heights2)); // Expected: 4
        
        // Test case 3
        int[] heights3 = {1, 2, 3, 4, 5};
        System.out.println("\nInput: " + Arrays.toString(heights3));
        System.out.println("Output: " + largestRectangleArea(heights3)); // Expected: 9
    }
}
```

### C++ Implementation

```cpp
#include <iostream>
#include <vector>
#include <stack>
#include <algorithm>

using namespace std;

/**
 * Find the largest rectangle area in histogram using stack-based approach.
 * 
 * @param heights Vector of bar heights
 * @return Area of largest rectangle
 */
int largestRectangleArea(vector<int>& heights) {
    stack<int> st;
    int maxArea = 0;
    int i = 0;
    int n = heights.size();
    
    while (i < n) {
        // If stack is empty or current height is greater than stack top
        if (st.empty() || heights[st.top()] <= heights[i]) {
            st.push(i);
            i++;
        } else {
            // Calculate area with current stack top as height
            int height = heights[st.top()];
            st.pop();
            int width = st.empty() ? i : i - st.top() - 1;
            int area = height * width;
            maxArea = max(maxArea, area);
        }
    }
    
    // Process remaining bars in stack
    while (!st.empty()) {
        int height = heights[st.top()];
        st.pop();
        int width = st.empty() ? i : i - st.top() - 1;
        int area = height * width;
        maxArea = max(maxArea, area);
    }
    
    return maxArea;
}

int main() {
    // Test case 1
    vector<int> heights1 = {2, 1, 5, 6, 2, 3};
    cout << "Input: ";
    for (int h : heights1) cout << h << " ";
    cout << endl;
    cout << "Output: " << largestRectangleArea(heights1) << endl; // Expected: 10
    
    // Test case 2
    vector<int> heights2 = {2, 4};
    cout << "\nInput: ";
    for (int h : heights2) cout << h << " ";
    cout << endl;
    cout << "Output: " << largestRectangleArea(heights2) << endl; // Expected: 4
    
    // Test case 3
    vector<int> heights3 = {1, 2, 3, 4, 5};
    cout << "\nInput: ";
    for (int h : heights3) cout << h << " ";
    cout << endl;
    cout << "Output: " << largestRectangleArea(heights3) << endl; // Expected: 9
    
    return 0;
}
```

## Step-by-Step Example Walkthrough

Let's trace through the algorithm with input `[2, 1, 5, 6, 2, 3]`:

### Mermaid Diagram - Step-by-Step Execution
```mermaid
graph TD
    subgraph "Step 1: i=0, height=2"
        S1[Stack: [0]<br/>No area calculation]
    end
    
    subgraph "Step 2: i=1, height=1"
        S2[Pop index 0<br/>Area = 2*1 = 2<br/>Stack: [1]]
    end
    
    subgraph "Step 3: i=2, height=5"
        S3[Push index 2<br/>Stack: [1,2]]
    end
    
    subgraph "Step 4: i=3, height=6"
        S4[Push index 3<br/>Stack: [1,2,3]]
    end
    
    subgraph "Step 5: i=4, height=2"
        S5[Pop index 3: Area = 6*1 = 6<br/>Pop index 2: Area = 5*2 = 10<br/>Push index 4<br/>Stack: [1,4]]
    end
    
    subgraph "Step 6: i=5, height=3"
        S6[Push index 5<br/>Stack: [1,4,5]]
    end
    
    S1 --> S2 --> S3 --> S4 --> S5 --> S6
    
    style S5 fill:#ffeb3b
    style S2 fill:#e1f5fe
    style S4 fill:#e1f5fe
```

### Detailed Steps:

#### Step 1: i = 0, height = 2
- Stack: `[0]` (index 0)
- No area calculation yet

#### Step 2: i = 1, height = 1
- Since 1 < 2, pop index 0
- Calculate area: height = 2, width = 1, area = 2 * 1 = 2
- Stack: `[1]` (index 1)

#### Step 3: i = 2, height = 5
- Since 5 > 1, push index 2
- Stack: `[1, 2]`

#### Step 4: i = 3, height = 6
- Since 6 > 5, push index 3
- Stack: `[1, 2, 3]`

#### Step 5: i = 4, height = 2
- Since 2 < 6, pop index 3
- Calculate area: height = 6, width = 1, area = 6 * 1 = 6
- Since 2 < 5, pop index 2
- Calculate area: height = 5, width = 2, area = 5 * 2 = 10
- Since 2 > 1, push index 4
- Stack: `[1, 4]`

#### Step 6: i = 5, height = 3
- Since 3 > 2, push index 5
- Stack: `[1, 4, 5]`

#### Final Processing:
- Process remaining bars in stack
- Final result: 10 (from step 5)

## Time and Space Complexity Analysis

### Mermaid Diagram - Complexity Analysis
```mermaid
graph LR
    subgraph "Time Complexity"
        TC1[Best Case: O(n)] --> TC2[Average Case: O(n)] --> TC3[Worst Case: O(n)]
    end
    
    subgraph "Space Complexity"
        SC1[Best Case: O(1)] --> SC2[Average Case: O(n)] --> SC3[Worst Case: O(n)]
    end
    
    subgraph "Operations"
        OP1[Push: O(1)] --> OP2[Pop: O(1)] --> OP3[Peek: O(1)]
    end
    
    style TC1 fill:#c8e6c9
    style TC2 fill:#c8e6c9
    style TC3 fill:#c8e6c9
    style SC1 fill:#e1f5fe
    style SC2 fill:#fff3e0
    style SC3 fill:#ffcdd2
```

### Time Complexity: O(n)
- Each bar is pushed and popped at most once
- Each operation (push/pop) takes O(1) time
- Total operations: O(n)

### Space Complexity: O(n)
- In worst case, all bars could be in the stack
- Example: `[1, 2, 3, 4, 5]`

### Mermaid Diagram - Stack Operations Visualization
```mermaid
graph TD
    subgraph "Stack Operations Over Time"
        T1[Time 1: Push 0] --> T2[Time 2: Pop 0, Push 1]
        T2 --> T3[Time 3: Push 2]
        T3 --> T4[Time 4: Push 3]
        T4 --> T5[Time 5: Pop 3, Pop 2, Push 4]
        T5 --> T6[Time 6: Push 5]
    end
    
    subgraph "Stack State"
        S1[Stack: [0]] --> S2[Stack: [1]]
        S2 --> S3[Stack: [1,2]]
        S3 --> S4[Stack: [1,2,3]]
        S4 --> S5[Stack: [1,4]]
        S5 --> S6[Stack: [1,4,5]]
    end
    
    style T1 fill:#e1f5fe
    style T2 fill:#fff3e0
    style T3 fill:#e1f5fe
    style T4 fill:#e1f5fe
    style T5 fill:#ffeb3b
    style T6 fill:#e1f5fe
```

## Edge Cases and Considerations

1. **Empty array**: Return 0
2. **Single element**: Return the height
3. **All same heights**: Area = height * array length
4. **Increasing heights**: Area = min(height) * array length
5. **Decreasing heights**: Process each bar individually

## Alternative Approaches

### Mermaid Diagram - Algorithm Comparison
```mermaid
graph TD
    subgraph "Algorithm Approaches"
        A1[Stack-Based<br/>O(n) time<br/>O(n) space] --> A2[Divide & Conquer<br/>O(n log n) time<br/>O(log n) space]
        A2 --> A3[Dynamic Programming<br/>O(n) time<br/>O(n) space]
        A3 --> A4[Brute Force<br/>O(n^2) time<br/>O(1) space]
    end
    
    subgraph "Efficiency Ranking"
        R1[🥇 Stack-Based] --> R2[🥈 Dynamic Programming]
        R2 --> R3[🥉 Divide & Conquer]
        R3 --> R4[4️⃣ Brute Force]
    end
    
    style A1 fill:#c8e6c9
    style A2 fill:#fff3e0
    style A3 fill:#e1f5fe
    style A4 fill:#ffcdd2
```

### 1. Divide and Conquer
- Find minimum height in range
- Calculate area with minimum height
- Recursively solve left and right subproblems
- Time Complexity: O(n log n) average, O(n^2) worst case

### 2. Dynamic Programming
- Precompute left and right boundaries for each bar
- Calculate area for each bar using boundaries
- Time Complexity: O(n)
- Space Complexity: O(n)

### Mermaid Diagram - Divide and Conquer Visualization
```mermaid
graph TD
    subgraph "Divide and Conquer Strategy"
        DC1[Original Array<br/>[2,1,5,6,2,3]] --> DC2[Find Min: 1 at index 1]
        DC2 --> DC3[Calculate Area: 1*6 = 6]
        DC3 --> DC4[Left Subproblem<br/>[2]] --> DC5[Right Subproblem<br/>[5,6,2,3]]
        DC4 --> DC6[Area: 2*1 = 2]
        DC5 --> DC7[Recursive calls...]
        
        DC6 --> DC8[Max Area = 10]
        DC7 --> DC8
    end
    
    style DC1 fill:#e3f2fd
    style DC2 fill:#fff3e0
    style DC3 fill:#ffeb3b
    style DC8 fill:#c8e6c9
```

## Applications

### Mermaid Diagram - Application Areas
```mermaid
mindmap
  root((Applications))
    Computer Graphics
      Largest rectangular regions
      UI layout optimization
      Screen space allocation
    Data Analysis
      Histogram analysis
      Statistical visualization
      Pattern recognition
    Image Processing
      Object detection
      Region analysis
      Feature extraction
    Database Systems
      Query optimization
      Indexing strategies
      Storage optimization
    Web Development
      Responsive design
      Layout algorithms
      Component sizing
```

1. **Computer Graphics**: Finding largest rectangular regions
2. **Data Analysis**: Histogram analysis and visualization
3. **Image Processing**: Object detection and region analysis
4. **Database Systems**: Query optimization and indexing
5. **Web Development**: Responsive design and layout algorithms

## Practice Problems

### Mermaid Diagram - Related Problems
```mermaid
graph LR
    subgraph "Stack-Based Problems"
        P1[Trapping Rain Water<br/>Similar stack approach] --> P2[Largest Rectangle<br/>in Histogram]
        P2 --> P3[Maximal Rectangle<br/>2D extension]
        P3 --> P4[Largest Rectangle<br/>in Binary Matrix]
    end
    
    subgraph "Two-Pointer Problems"
        P5[Container With<br/>Most Water] --> P6[Two Sum<br/>Sorted Array]
    end
    
    subgraph "Dynamic Programming"
        P7[Maximum Subarray<br/>Sum] --> P8[Longest Increasing<br/>Subsequence]
    end
    
    P2 -.-> P5
    P2 -.-> P7
    
    style P2 fill:#ffeb3b
    style P1 fill:#e1f5fe
    style P3 fill:#e1f5fe
    style P4 fill:#e1f5fe
    style P5 fill:#fff3e0
    style P7 fill:#fff3e0
```

1. **Trapping Rain Water**: Similar stack-based approach
2. **Maximal Rectangle**: 2D version of this problem
3. **Container With Most Water**: Two-pointer approach
4. **Largest Rectangle in Binary Matrix**: Extension to 2D
5. **Two Sum (Sorted Array)**: Two-pointer technique
6. **Maximum Subarray Sum**: Dynamic programming approach

## Conclusion

The stack-based approach is the most efficient solution for the Largest Rectangle in Histogram problem, providing O(n) time complexity. The key insight is using a monotonic stack to maintain bars in ascending order and calculating areas when we encounter a smaller bar.

This problem demonstrates the power of stack data structure in solving geometric and optimization problems efficiently.
