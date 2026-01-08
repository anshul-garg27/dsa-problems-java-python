#!/usr/bin/env python3
"""
Different ways to generate diagrams for Largest Rectangle in Histogram problem
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from matplotlib.patches import Rectangle
import networkx as nx

def create_matplotlib_histogram():
    """Create histogram visualization using matplotlib"""
    print("=== Matplotlib Histogram Visualization ===")
    
    # Sample data
    heights = [2, 1, 5, 6, 2, 3]
    indices = list(range(len(heights)))
    
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Create bars
    bars = ax.bar(indices, heights, color='skyblue', edgecolor='navy', alpha=0.7)
    
    # Highlight the largest rectangle
    largest_rect = Rectangle((2, 0), 2, 5, linewidth=2, edgecolor='red', 
                           facecolor='red', alpha=0.3, label='Largest Rectangle (Area=10)')
    ax.add_patch(largest_rect)
    
    # Customize the plot
    ax.set_xlabel('Bar Index')
    ax.set_ylabel('Height')
    ax.set_title('Largest Rectangle in Histogram')
    ax.set_xticks(indices)
    ax.set_xticklabels([f'Index {i}' for i in indices])
    ax.grid(True, alpha=0.3)
    ax.legend()
    
    # Add value labels on bars
    for i, (bar, height) in enumerate(zip(bars, heights)):
        ax.text(bar.get_x() + bar.get_width()/2, height + 0.1, 
                str(height), ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('histogram_matplotlib.png', dpi=300, bbox_inches='tight')
    print("✓ Saved as 'histogram_matplotlib.png'")
    plt.show()

def create_networkx_graph():
    """Create algorithm flow graph using networkx"""
    print("\n=== NetworkX Algorithm Flow Graph ===")
    
    # Create directed graph
    G = nx.DiGraph()
    
    # Add nodes
    nodes = [
        ('start', 'Start: heights array'),
        ('init', 'Initialize stack and maxArea'),
        ('loop', 'i < heights.length?'),
        ('check', 'Stack empty OR heights[stack.top] <= heights[i]?'),
        ('push', 'Push i onto stack'),
        ('pop', 'Pop from stack'),
        ('calc', 'Calculate area'),
        ('update', 'Update maxArea'),
        ('process', 'Process remaining stack'),
        ('return', 'Return maxArea'),
        ('end', 'End')
    ]
    
    for node_id, label in nodes:
        G.add_node(node_id, label=label)
    
    # Add edges
    edges = [
        ('start', 'init'),
        ('init', 'loop'),
        ('loop', 'check'),
        ('check', 'push'),
        ('check', 'pop'),
        ('push', 'loop'),
        ('pop', 'calc'),
        ('calc', 'update'),
        ('update', 'loop'),
        ('loop', 'process'),
        ('process', 'return'),
        ('return', 'end')
    ]
    
    G.add_edges_from(edges)
    
    # Create the plot
    plt.figure(figsize=(12, 8))
    pos = nx.spring_layout(G, k=3, iterations=50)
    
    # Draw nodes
    nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=3000)
    nx.draw_networkx_edges(G, pos, edge_color='gray', arrows=True, arrowsize=20)
    
    # Draw labels
    labels = {node: G.nodes[node]['label'] for node in G.nodes()}
    nx.draw_networkx_labels(G, pos, labels, font_size=8, font_weight='bold')
    
    plt.title('Algorithm Flow Graph (NetworkX)')
    plt.axis('off')
    plt.tight_layout()
    plt.savefig('algorithm_networkx.png', dpi=300, bbox_inches='tight')
    print("✓ Saved as 'algorithm_networkx.png'")
    plt.show()

def create_ascii_diagrams():
    """Create ASCII art diagrams"""
    print("\n=== ASCII Art Diagrams ===")
    
    # Histogram ASCII
    print("1. Histogram ASCII Representation:")
    heights = [2, 1, 5, 6, 2, 3]
    max_height = max(heights)
    
    for level in range(max_height, 0, -1):
        line = ""
        for height in heights:
            if height >= level:
                line += "██ "
            else:
                line += "   "
        print(line)
    
    print("-" * (len(heights) * 3))
    for height in heights:
        print(f"{height:2} ", end="")
    print()
    
    # Algorithm flow ASCII
    print("\n2. Algorithm Flow ASCII:")
    print("┌─────────────────────────────────────────────────────────┐")
    print("│                Algorithm Flow                          │")
    print("├─────────────────────────────────────────────────────────┤")
    print("│  Start → Init → Loop Check → Decision                  │")
    print("│                    ↓                                   │")
    print("│                 Push/Pop                               │")
    print("│                    ↓                                   │")
    print("│              Calculate Area                            │")
    print("│                    ↓                                   │")
    print("│              Update maxArea                            │")
    print("│                    ↓                                   │")
    print("│                 Continue/End                          │")
    print("└─────────────────────────────────────────────────────────┘")

def create_plotly_interactive():
    """Create interactive visualization using plotly"""
    try:
        import plotly.graph_objects as go
        from plotly.subplots import make_subplots
        
        print("\n=== Plotly Interactive Visualization ===")
        
        # Sample data
        heights = [2, 1, 5, 6, 2, 3]
        indices = list(range(len(heights)))
        
        # Create subplots
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Histogram Bars', 'Algorithm Performance'),
            vertical_spacing=0.1
        )
        
        # Add histogram bars
        fig.add_trace(
            go.Bar(x=indices, y=heights, name='Bar Heights',
                   marker_color='lightblue', marker_line_color='navy'),
            row=1, col=1
        )
        
        # Add largest rectangle highlight
        fig.add_trace(
            go.Bar(x=[2, 3], y=[5, 5], name='Largest Rectangle',
                   marker_color='red', marker_line_color='darkred', opacity=0.6),
            row=1, col=1
        )
        
        # Add performance line (simulated)
        x_perf = np.linspace(0, len(heights), 100)
        y_perf = 10 * np.exp(-x_perf/len(heights))  # Simulated performance curve
        fig.add_trace(
            go.Scatter(x=x_perf, y=y_perf, name='Performance Curve',
                      line=dict(color='green', width=2)),
            row=2, col=1
        )
        
        # Update layout
        fig.update_layout(
            title='Interactive Largest Rectangle in Histogram',
            showlegend=True,
            height=600
        )
        
        # Update axes
        fig.update_xaxes(title_text='Bar Index', row=1, col=1)
        fig.update_yaxes(title_text='Height', row=1, col=1)
        fig.update_xaxes(title_text='Time', row=2, col=1)
        fig.update_yaxes(title_text='Performance', row=2, col=1)
        
        # Save as HTML for interactive viewing
        fig.write_html('histogram_plotly.html')
        print("✓ Saved as 'histogram_plotly.html' (open in browser)")
        
        # Show in notebook if available
        fig.show()
        
    except ImportError:
        print("Plotly not installed. Install with: pip install plotly")

def create_graphviz_example():
    """Create Graphviz DOT language example"""
    print("\n=== Graphviz DOT Language Example ===")
    
    dot_code = '''
digraph AlgorithmFlow {
    // Graph settings
    rankdir=TB;
    node [shape=box, style=filled, fontname="Arial"];
    edge [fontname="Arial"];
    
    // Nodes
    start [label="Start: heights array", fillcolor="lightblue"];
    init [label="Initialize stack and maxArea", fillcolor="lightblue"];
    loop [label="i < heights.length?", shape=diamond, fillcolor="lightyellow"];
    check [label="Stack empty OR heights[stack.top] <= heights[i]?", shape=diamond, fillcolor="lightyellow"];
    push [label="Push i onto stack", fillcolor="lightgreen"];
    pop [label="Pop from stack", fillcolor="lightcoral"];
    calc [label="Calculate area", fillcolor="lightgreen"];
    update [label="Update maxArea", fillcolor="lightgreen"];
    process [label="Process remaining stack", fillcolor="lightblue"];
    return [label="Return maxArea", fillcolor="lightgreen"];
    end [label="End", fillcolor="lightcoral"];
    
    // Edges
    start -> init;
    init -> loop;
    loop -> check [label="Yes"];
    check -> push [label="Yes"];
    check -> pop [label="No"];
    push -> loop;
    pop -> calc;
    calc -> update;
    update -> loop;
    loop -> process [label="No"];
    process -> return;
    return -> end;
}
'''
    
    # Save DOT file
    with open('algorithm_flow.dot', 'w') as f:
        f.write(dot_code)
    
    print("✓ Saved as 'algorithm_flow.dot'")
    print("To generate image, install Graphviz and run:")
    print("  dot -Tpng algorithm_flow.dot -o algorithm_flow.png")
    
    # Try to generate image if graphviz is available
    try:
        import subprocess
        result = subprocess.run(['dot', '-Tpng', 'algorithm_flow.dot', '-o', 'algorithm_flow.png'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ Generated 'algorithm_flow.png'")
        else:
            print("Graphviz not available or error occurred")
    except FileNotFoundError:
        print("Graphviz not installed. Install with: brew install graphviz (macOS)")

def create_plantuml_example():
    """Create PlantUML example"""
    print("\n=== PlantUML Example ===")
    
    plantuml_code = '''
@startuml AlgorithmFlow
!theme plain
skinparam backgroundColor white
skinparam defaultFontName Arial

title Largest Rectangle in Histogram Algorithm

start
:Initialize stack and maxArea;
:i = 0;

while (i < heights.length?) is (Yes)
    if (Stack empty OR heights[stack.top] <= heights[i]?) then (Yes)
        :Push i onto stack;
        :i++;
    else (No)
        :Pop from stack;
        :Calculate area;
        :Update maxArea;
    endif
endwhile (No)

:Process remaining stack;
while (Stack not empty?) is (No)
    :Pop and calculate area;
    :Update maxArea;
endwhile (Yes)

:Return maxArea;
stop

@enduml
'''
    
    # Save PlantUML file
    with open('algorithm_flow.puml', 'w') as f:
        f.write(plantuml_code)
    
    print("✓ Saved as 'algorithm_flow.puml'")
    print("To generate image, install PlantUML and run:")
    print("  java -jar plantuml.jar algorithm_flow.puml")

if __name__ == "__main__":
    print("🎨 Diagram Generation Examples for Largest Rectangle in Histogram")
    print("=" * 70)
    
    # Create different types of diagrams
    create_matplotlib_histogram()
    create_networkx_graph()
    create_ascii_diagrams()
    create_plotly_interactive()
    create_graphviz_example()
    create_plantuml_example()
    
    print("\n🎯 Summary of Diagram Generation Methods:")
    print("1. Matplotlib: Professional static charts, great for publications")
    print("2. NetworkX: Complex graph structures and algorithms")
    print("3. ASCII Art: Universal compatibility, lightweight")
    print("4. Plotly: Interactive web-based visualizations")
    print("5. Graphviz: Powerful graph layout algorithms")
    print("6. PlantUML: Simple UML-style diagrams")
    
    print("\n💡 Choose based on your needs:")
    print("- Static documentation: Matplotlib, Graphviz")
    print("- Interactive web: Plotly, D3.js")
    print("- Simple diagrams: PlantUML, ASCII")
    print("- Complex graphs: NetworkX, Graphviz")

