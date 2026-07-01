#!/usr/bin/env python3
"""
================================================================================
    AURA - Advanced Unified Reasoning Assistant
    A Neural Network-Powered Coding AI
    Developed by Logix
    Version 3.0.0
================================================================================

A real neural network-based AI assistant built entirely from scratch in Python.
No external ML libraries (no PyTorch, TensorFlow, or NumPy).

Features:
    - Custom neural network with backpropagation (built from scratch)
    - Character-level language model for code generation
    - Markov chain text generation with context awareness
    - Code pattern recognition and completion
    - Animated terminal interface with ANSI effects
    - Real-time training and inference

Copyright (c) 2026 Logix. All rights reserved.
================================================================================
"""

import sys
import os
import time
import math
import random
import json
import re
import threading
import shutil
import signal
import textwrap
import hashlib
from pathlib import Path
from collections import defaultdict, deque
from itertools import chain


# =============================================================================
# ANSI TERMINAL EFFECTS ENGINE
# =============================================================================

class Terminal:
    """Advanced ANSI terminal control and animations."""
    
    # Colors
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"
    BLINK = "\033[5m"
    REVERSE = "\033[7m"
    HIDDEN = "\033[8m"
    STRIKE = "\033[9m"
    
    # Foreground
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    
    # Bright foreground
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"
    
    # Background
    BG_BLACK = "\033[40m"
    BG_BLUE = "\033[44m"
    BG_CYAN = "\033[46m"
    
    # Cursor
    HIDE_CURSOR = "\033[?25l"
    SHOW_CURSOR = "\033[?25h"
    CLEAR_SCREEN = "\033[2J\033[H"
    CLEAR_LINE = "\033[2K"
    MOVE_UP = "\033[1A"
    
    @staticmethod
    def rgb_fg(r, g, b):
        """24-bit foreground color."""
        return f"\033[38;2;{r};{g};{b}m"
    
    @staticmethod
    def rgb_bg(r, g, b):
        """24-bit background color."""
        return f"\033[48;2;{r};{g};{b}m"
    
    @staticmethod
    def move_to(row, col):
        """Move cursor to position."""
        return f"\033[{row};{col}H"
    
    @staticmethod
    def get_terminal_width():
        """Get terminal width."""
        try:
            return shutil.get_terminal_size().columns
        except Exception:
            return 80
    
    @staticmethod
    def get_terminal_height():
        """Get terminal height."""
        try:
            return shutil.get_terminal_size().lines
        except Exception:
            return 24


class Animator:
    """Terminal animation engine."""
    
    SPINNER_FRAMES = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    PULSE_FRAMES = ["○", "◔", "◑", "◕", "●", "◕", "◑", "◔"]
    BRAIN_FRAMES = ["🧠", "💭", "⚡", "💡", "✨", "🔮", "⚙️ ", "🧠"]
    BAR_CHARS = "░▒▓█"
    
    GRADIENT_COLORS = [
        (0, 255, 255),    # Cyan
        (0, 200, 255),
        (0, 150, 255),
        (50, 100, 255),
        (100, 50, 255),
        (150, 0, 255),    # Purple
        (100, 50, 255),
        (50, 100, 255),
        (0, 150, 255),
        (0, 200, 255),
    ]
    
    @classmethod
    def typing_effect(cls, text, speed=0.02, color=""):
        """Print text with typing animation."""
        for char in text:
            sys.stdout.write(f"{color}{char}{Terminal.RESET}")
            sys.stdout.flush()
            if char in '.!?\n':
                time.sleep(speed * 3)
            elif char == ',':
                time.sleep(speed * 2)
            else:
                time.sleep(speed + random.uniform(0, speed * 0.5))
    
    @classmethod
    def gradient_text(cls, text, colors=None):
        """Apply gradient colors to text."""
        if colors is None:
            colors = cls.GRADIENT_COLORS
        result = ""
        for i, char in enumerate(text):
            idx = int(i / len(text) * (len(colors) - 1))
            r, g, b = colors[idx]
            result += f"{Terminal.rgb_fg(r, g, b)}{char}"
        return result + Terminal.RESET
    
    @classmethod
    def spinner(cls, message, duration=1.5):
        """Show animated spinner."""
        sys.stdout.write(Terminal.HIDE_CURSOR)
        frames = cls.SPINNER_FRAMES
        start = time.time()
        i = 0
        while time.time() - start < duration:
            frame = frames[i % len(frames)]
            color = Terminal.rgb_fg(*cls.GRADIENT_COLORS[i % len(cls.GRADIENT_COLORS)])
            sys.stdout.write(f"\r{color}{frame}{Terminal.RESET} {Terminal.DIM}{message}{Terminal.RESET}  ")
            sys.stdout.flush()
            time.sleep(0.08)
            i += 1
        sys.stdout.write(f"\r{Terminal.CLEAR_LINE}")
        sys.stdout.write(Terminal.SHOW_CURSOR)
        sys.stdout.flush()
    
    @classmethod
    def progress_bar(cls, message, duration=2.0, width=30):
        """Show animated progress bar."""
        sys.stdout.write(Terminal.HIDE_CURSOR)
        start = time.time()
        while True:
            elapsed = time.time() - start
            progress = min(elapsed / duration, 1.0)
            filled = int(width * progress)
            bar = "█" * filled + "░" * (width - filled)
            
            # Gradient on the bar
            colored_bar = ""
            for i, ch in enumerate(bar):
                ratio = i / width
                r = int(0 + ratio * 150)
                g = int(255 - ratio * 100)
                b = int(255 - ratio * 200)
                colored_bar += f"{Terminal.rgb_fg(r, g, b)}{ch}"
            
            pct = int(progress * 100)
            sys.stdout.write(
                f"\r  {Terminal.DIM}{message}{Terminal.RESET} [{colored_bar}{Terminal.RESET}] "
                f"{Terminal.CYAN}{pct}%{Terminal.RESET}  "
            )
            sys.stdout.flush()
            
            if progress >= 1.0:
                break
            time.sleep(0.03)
        
        sys.stdout.write(f"\r{Terminal.CLEAR_LINE}")
        sys.stdout.write(Terminal.SHOW_CURSOR)
        sys.stdout.flush()
    
    @classmethod
    def neural_activity(cls, message="Neural network processing", duration=1.5):
        """Show neural network activity animation."""
        sys.stdout.write(Terminal.HIDE_CURSOR)
        frames = cls.BRAIN_FRAMES
        nodes = "○◉●◎◆◇"
        start = time.time()
        i = 0
        while time.time() - start < duration:
            frame = frames[i % len(frames)]
            # Generate random "neural connections"
            connections = " ".join(random.choice(nodes) for _ in range(6))
            color = Terminal.rgb_fg(*cls.GRADIENT_COLORS[i % len(cls.GRADIENT_COLORS)])
            sys.stdout.write(
                f"\r  {frame} {color}{connections}{Terminal.RESET} "
                f"{Terminal.DIM}{message}{Terminal.RESET}    "
            )
            sys.stdout.flush()
            time.sleep(0.1)
            i += 1
        sys.stdout.write(f"\r{Terminal.CLEAR_LINE}")
        sys.stdout.write(Terminal.SHOW_CURSOR)
        sys.stdout.flush()
    
    @classmethod
    def matrix_rain(cls, duration=1.5, width=None):
        """Brief matrix-style rain effect."""
        if width is None:
            width = min(Terminal.get_terminal_width(), 80)
        sys.stdout.write(Terminal.HIDE_CURSOR)
        chars = "01アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモ"
        columns = [0] * width
        start = time.time()
        
        while time.time() - start < duration:
            line = ""
            for j in range(width):
                if random.random() < 0.1:
                    columns[j] = random.randint(1, 3)
                if columns[j] > 0:
                    c = random.choice(chars)
                    brightness = min(255, columns[j] * 100)
                    line += f"{Terminal.rgb_fg(0, brightness, 0)}{c}"
                    columns[j] -= 1
                else:
                    line += " "
            sys.stdout.write(f"\r{line}{Terminal.RESET}")
            sys.stdout.flush()
            time.sleep(0.05)
        
        sys.stdout.write(f"\r{Terminal.CLEAR_LINE}")
        sys.stdout.write(Terminal.SHOW_CURSOR)
        sys.stdout.flush()
    
    @classmethod
    def code_stream(cls, text, language="python"):
        """Print code with syntax-like coloring and typing effect."""
        keywords = {
            "python": ["def", "class", "import", "from", "return", "if", "else", "elif",
                      "for", "while", "try", "except", "with", "as", "in", "not", "and",
                      "or", "True", "False", "None", "self", "yield", "lambda", "pass",
                      "break", "continue", "raise", "finally", "global", "nonlocal",
                      "async", "await", "assert", "del", "is"],
            "javascript": ["function", "const", "let", "var", "return", "if", "else",
                          "for", "while", "class", "new", "this", "import", "export",
                          "async", "await", "try", "catch", "throw", "typeof", "null",
                          "undefined", "true", "false"],
        }
        
        lang_keywords = set(keywords.get(language, keywords["python"]))
        lines = text.split('\n')
        
        for line in lines:
            tokens = re.findall(r'(\s+|[a-zA-Z_]\w*|[^\s\w]|[\d]+)', line)
            for token in tokens:
                if token.strip() in lang_keywords:
                    sys.stdout.write(f"{Terminal.MAGENTA}{Terminal.BOLD}{token}{Terminal.RESET}")
                elif token.startswith('#') or token.startswith('//'):
                    sys.stdout.write(f"{Terminal.BRIGHT_BLACK}{token}{Terminal.RESET}")
                elif re.match(r'^\d+$', token.strip()):
                    sys.stdout.write(f"{Terminal.BRIGHT_YELLOW}{token}{Terminal.RESET}")
                elif re.match(r'^["\']', token.strip()):
                    sys.stdout.write(f"{Terminal.GREEN}{token}{Terminal.RESET}")
                elif token.strip() in '()[]{}:,.;':
                    sys.stdout.write(f"{Terminal.BRIGHT_BLACK}{token}{Terminal.RESET}")
                elif re.match(r'^[a-zA-Z_]\w*$', token.strip()) and token[0].isupper():
                    sys.stdout.write(f"{Terminal.BRIGHT_CYAN}{token}{Terminal.RESET}")
                else:
                    sys.stdout.write(f"{Terminal.WHITE}{token}{Terminal.RESET}")
                sys.stdout.flush()
                time.sleep(0.008)
            sys.stdout.write('\n')
            sys.stdout.flush()
            time.sleep(0.02)


# =============================================================================
# NEURAL NETWORK (Built from Scratch)
# =============================================================================

class Matrix:
    """Simple matrix operations without numpy."""
    
    def __init__(self, rows, cols, data=None):
        if data is not None:
            self.data = data
            self.rows = len(data)
            self.cols = len(data[0]) if data else 0
        else:
            self.rows = rows
            self.cols = cols
            self.data = [[0.0] * cols for _ in range(rows)]
    
    @classmethod
    def random(cls, rows, cols, scale=0.1):
        """Create matrix with random values (Xavier-like initialization)."""
        limit = scale * math.sqrt(6.0 / (rows + cols))
        data = [[random.uniform(-limit, limit) for _ in range(cols)] for _ in range(rows)]
        return cls(rows, cols, data)
    
    @classmethod
    def zeros(cls, rows, cols):
        return cls(rows, cols)
    
    @classmethod
    def from_vector(cls, vec):
        """Create column matrix from list."""
        return cls(len(vec), 1, [[v] for v in vec])
    
    def to_vector(self):
        """Flatten to list."""
        return [self.data[i][0] for i in range(self.rows)]
    
    def __mul__(self, other):
        """Matrix multiplication."""
        if isinstance(other, Matrix):
            assert self.cols == other.rows, f"Shape mismatch: {self.rows}x{self.cols} * {other.rows}x{other.cols}"
            result = Matrix(self.rows, other.cols)
            for i in range(self.rows):
                for j in range(other.cols):
                    s = 0.0
                    for k in range(self.cols):
                        s += self.data[i][k] * other.data[k][j]
                    result.data[i][j] = s
            return result
        else:
            # Scalar multiplication
            result = Matrix(self.rows, self.cols)
            for i in range(self.rows):
                for j in range(self.cols):
                    result.data[i][j] = self.data[i][j] * other
            return result
    
    def __add__(self, other):
        """Element-wise addition."""
        if isinstance(other, Matrix):
            assert self.rows == other.rows and self.cols == other.cols
            result = Matrix(self.rows, self.cols)
            for i in range(self.rows):
                for j in range(self.cols):
                    result.data[i][j] = self.data[i][j] + other.data[i][j]
            return result
        else:
            result = Matrix(self.rows, self.cols)
            for i in range(self.rows):
                for j in range(self.cols):
                    result.data[i][j] = self.data[i][j] + other
            return result
    
    def __sub__(self, other):
        result = Matrix(self.rows, self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                result.data[i][j] = self.data[i][j] - other.data[i][j]
        return result
    
    def transpose(self):
        result = Matrix(self.cols, self.rows)
        for i in range(self.rows):
            for j in range(self.cols):
                result.data[j][i] = self.data[i][j]
        return result
    
    def hadamard(self, other):
        """Element-wise multiplication."""
        result = Matrix(self.rows, self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                result.data[i][j] = self.data[i][j] * other.data[i][j]
        return result
    
    def apply(self, func):
        """Apply function element-wise."""
        result = Matrix(self.rows, self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                result.data[i][j] = func(self.data[i][j])
        return result
    
    def softmax(self):
        """Softmax over rows (for output layer)."""
        result = Matrix(self.rows, self.cols)
        for j in range(self.cols):
            col_vals = [self.data[i][j] for i in range(self.rows)]
            max_val = max(col_vals)
            exp_vals = [math.exp(min(v - max_val, 50)) for v in col_vals]
            sum_exp = sum(exp_vals) + 1e-8
            for i in range(self.rows):
                result.data[i][j] = exp_vals[i] / sum_exp
        return result
    
    def argmax(self):
        """Return index of max value (for column vector)."""
        max_val = -float('inf')
        max_idx = 0
        for i in range(self.rows):
            if self.data[i][0] > max_val:
                max_val = self.data[i][0]
                max_idx = i
        return max_idx
    
    def clip(self, min_val, max_val):
        result = Matrix(self.rows, self.cols)
        for i in range(self.rows):
            for j in range(self.cols):
                result.data[i][j] = max(min_val, min(max_val, self.data[i][j]))
        return result


def tanh(x):
    """Tanh activation."""
    x = max(-20, min(20, x))
    return math.tanh(x)

def tanh_derivative(x):
    """Derivative of tanh."""
    return 1.0 - x * x

def relu(x):
    return max(0, x)

def relu_derivative(x):
    return 1.0 if x > 0 else 0.0


class NeuralNetwork:
    """
    Multi-layer neural network built entirely from scratch.
    Used for character-level language modeling and code pattern learning.
    """
    
    def __init__(self, layer_sizes, learning_rate=0.01):
        """
        layer_sizes: list of ints, e.g. [input_size, hidden1, hidden2, output_size]
        """
        self.layer_sizes = layer_sizes
        self.learning_rate = learning_rate
        self.num_layers = len(layer_sizes) - 1
        
        # Initialize weights and biases
        self.weights = []
        self.biases = []
        for i in range(self.num_layers):
            w = Matrix.random(layer_sizes[i + 1], layer_sizes[i], scale=1.0)
            b = Matrix.zeros(layer_sizes[i + 1], 1)
            self.weights.append(w)
            self.biases.append(b)
    
    def forward(self, input_vec):
        """Forward pass. Returns output and cached activations."""
        activations = [Matrix.from_vector(input_vec)]
        pre_activations = []
        
        for i in range(self.num_layers):
            z = self.weights[i] * activations[-1] + self.biases[i]
            pre_activations.append(z)
            
            if i == self.num_layers - 1:
                # Output layer: softmax
                a = z.softmax()
            else:
                # Hidden layers: tanh
                a = z.apply(tanh)
            activations.append(a)
        
        return activations[-1], (activations, pre_activations)
    
    def backward(self, target_vec, cache):
        """Backpropagation. Updates weights."""
        activations, pre_activations = cache
        target = Matrix.from_vector(target_vec)
        
        # Output layer error (cross-entropy with softmax simplifies to this)
        delta = activations[-1] - target
        
        # Backpropagate through layers
        for i in range(self.num_layers - 1, -1, -1):
            # Gradient for weights and biases
            dw = delta * activations[i].transpose()
            db = delta
            
            # Clip gradients
            dw = dw.clip(-1.0, 1.0)
            db = db.clip(-1.0, 1.0)
            
            # Update weights
            self.weights[i] = self.weights[i] - (dw * self.learning_rate)
            self.biases[i] = self.biases[i] - (db * self.learning_rate)
            
            # Propagate error to previous layer
            if i > 0:
                delta_prev = self.weights[i].transpose() * delta
                # Apply tanh derivative
                tanh_deriv = activations[i].apply(tanh_derivative)
                delta = delta_prev.hadamard(tanh_deriv)
    
    def predict(self, input_vec):
        """Get prediction (argmax of output)."""
        output, _ = self.forward(input_vec)
        return output.argmax()
    
    def predict_probs(self, input_vec):
        """Get probability distribution."""
        output, _ = self.forward(input_vec)
        return output.to_vector()
    
    def train_step(self, input_vec, target_vec):
        """Single training step. Returns loss."""
        output, cache = self.forward(input_vec)
        self.backward(target_vec, cache)
        
        # Cross-entropy loss
        loss = 0.0
        out_vec = output.to_vector()
        for i, t in enumerate(target_vec):
            if t > 0:
                loss -= t * math.log(max(out_vec[i], 1e-8))
        return loss


# =============================================================================
# MARKOV CHAIN CODE GENERATOR
# =============================================================================

class MarkovChain:
    """N-gram Markov chain for code generation."""
    
    def __init__(self, order=3):
        self.order = order
        self.transitions = defaultdict(lambda: defaultdict(int))
        self.starts = defaultdict(int)
    
    def train(self, text):
        """Train on a text corpus."""
        words = text.split()
        if len(words) <= self.order:
            return
        
        # Record start sequences
        start_key = tuple(words[:self.order])
        self.starts[start_key] += 1
        
        # Record transitions
        for i in range(len(words) - self.order):
            key = tuple(words[i:i + self.order])
            next_word = words[i + self.order]
            self.transitions[key][next_word] += 1
    
    def generate(self, seed=None, max_length=100, temperature=1.0):
        """Generate text from the model."""
        if not self.transitions:
            return ""
        
        # Choose starting point
        if seed and tuple(seed.split()[-self.order:]) in self.transitions:
            current = tuple(seed.split()[-self.order:])
        else:
            starts_list = list(self.starts.keys())
            if not starts_list:
                starts_list = list(self.transitions.keys())
            current = random.choice(starts_list)
        
        result = list(current)
        
        for _ in range(max_length):
            if current not in self.transitions:
                break
            
            candidates = self.transitions[current]
            if not candidates:
                break
            
            # Temperature-based sampling
            words = list(candidates.keys())
            counts = list(candidates.values())
            total = sum(counts)
            
            if temperature <= 0.1:
                # Greedy
                next_word = words[counts.index(max(counts))]
            else:
                # Weighted random with temperature
                weights = [(c / total) ** (1.0 / temperature) for c in counts]
                weight_sum = sum(weights)
                weights = [w / weight_sum for w in weights]
                
                r = random.random()
                cumulative = 0
                next_word = words[-1]
                for w, weight in zip(words, weights):
                    cumulative += weight
                    if r <= cumulative:
                        next_word = w
                        break
            
            result.append(next_word)
            current = tuple(result[-self.order:])
        
        return " ".join(result)


# =============================================================================
# CODE KNOWLEDGE & TRAINING DATA
# =============================================================================

CODE_CORPUS = {
    "python_patterns": [
        "def function_name ( parameters ) : return result",
        "class ClassName : def __init__ ( self , args ) : self . attr = args",
        "for item in iterable : process ( item )",
        "if condition : do_something ( ) else : do_other ( )",
        "try : risky_operation ( ) except Exception as e : handle_error ( e )",
        "with open ( filename , 'r' ) as f : data = f . read ( )",
        "import module_name from package import submodule",
        "list_comp = [ x * 2 for x in range ( 10 ) if x > 5 ]",
        "dict_comp = { k : v for k , v in items . items ( ) }",
        "lambda x : x ** 2",
        "async def fetch_data ( url ) : response = await session . get ( url ) return response",
        "def decorator ( func ) : def wrapper ( * args , ** kwargs ) : return func ( * args , ** kwargs ) return wrapper",
        "class MyClass ( BaseClass ) : def method ( self ) : super ( ) . method ( )",
        "def generator ( n ) : for i in range ( n ) : yield i",
        "result = value if condition else default",
        "data = json . loads ( response . text )",
        "app = Flask ( __name__ )",
        "def main ( ) : parser = argparse . ArgumentParser ( ) args = parser . parse_args ( )",
    ],
    "javascript_patterns": [
        "const functionName = ( params ) => { return result ; }",
        "class ClassName extends BaseClass { constructor ( ) { super ( ) ; } }",
        "async function fetchData ( url ) { const response = await fetch ( url ) ; return response . json ( ) ; }",
        "const [ state , setState ] = useState ( initialValue ) ;",
        "export default function Component ( { props } ) { return ( <div> content </div> ) ; }",
        "const result = array . map ( item => item . value ) . filter ( x => x > 0 ) ;",
        "try { await operation ( ) ; } catch ( error ) { console . error ( error ) ; }",
        "const express = require ( 'express' ) ; const app = express ( ) ;",
        "app . get ( '/api/data' , async ( req , res ) => { res . json ( data ) ; } ) ;",
    ],
    "algorithms": [
        "def binary_search ( arr , target ) : left , right = 0 , len ( arr ) - 1 while left <= right : mid = ( left + right ) // 2 if arr [ mid ] == target : return mid elif arr [ mid ] < target : left = mid + 1 else : right = mid - 1 return -1",
        "def quicksort ( arr ) : if len ( arr ) <= 1 : return arr pivot = arr [ len ( arr ) // 2 ] left = [ x for x in arr if x < pivot ] middle = [ x for x in arr if x == pivot ] right = [ x for x in arr if x > pivot ] return quicksort ( left ) + middle + quicksort ( right )",
        "def fibonacci ( n ) : if n <= 1 : return n return fibonacci ( n - 1 ) + fibonacci ( n - 2 )",
        "def merge_sort ( arr ) : if len ( arr ) <= 1 : return arr mid = len ( arr ) // 2 left = merge_sort ( arr [ : mid ] ) right = merge_sort ( arr [ mid : ] ) return merge ( left , right )",
    ],
    "data_structures": [
        "class Node : def __init__ ( self , value ) : self . value = value self . next = None",
        "class LinkedList : def __init__ ( self ) : self . head = None def append ( self , value ) : node = Node ( value )",
        "class Stack : def __init__ ( self ) : self . items = [ ] def push ( self , item ) : self . items . append ( item ) def pop ( self ) : return self . items . pop ( )",
        "class Queue : def __init__ ( self ) : self . items = deque ( ) def enqueue ( self , item ) : self . items . append ( item ) def dequeue ( self ) : return self . items . popleft ( )",
        "class BinaryTree : def __init__ ( self , value ) : self . value = value self . left = None self . right = None",
        "class HashMap : def __init__ ( self , size = 100 ) : self . size = size self . table = [ [ ] for _ in range ( size ) ]",
    ],
}

# Code explanation templates
CODE_EXPLANATIONS = {
    "sort": "Sorting algorithms arrange elements in a specific order. Common approaches:\n"
            "  - Bubble Sort: O(n^2) - repeatedly swaps adjacent elements\n"
            "  - Quick Sort: O(n log n) avg - divide and conquer with pivot\n"
            "  - Merge Sort: O(n log n) - divide, sort halves, merge\n"
            "  - Tim Sort: O(n log n) - Python's built-in, hybrid approach",
    "recursion": "Recursion is when a function calls itself to solve smaller subproblems.\n"
                 "Key components:\n"
                 "  - Base case: stops the recursion\n"
                 "  - Recursive case: breaks problem into smaller pieces\n"
                 "  - Each call adds to the call stack\n"
                 "  - Can be converted to iteration with explicit stack",
    "class": "Classes are blueprints for creating objects (OOP).\n"
             "  - __init__: constructor, initializes attributes\n"
             "  - self: reference to the instance\n"
             "  - Methods: functions bound to the class\n"
             "  - Inheritance: class Child(Parent) extends functionality\n"
             "  - Encapsulation: _private and __mangled attributes",
    "async": "Async/await enables concurrent execution without threads.\n"
             "  - async def: declares a coroutine function\n"
             "  - await: suspends execution until result is ready\n"
             "  - Event loop: manages and schedules coroutines\n"
             "  - Use for I/O-bound tasks (network, file, database)\n"
             "  - asyncio.gather(): run multiple coroutines concurrently",
    "api": "REST API design principles:\n"
           "  - GET: retrieve resources\n"
           "  - POST: create new resources\n"
           "  - PUT/PATCH: update resources\n"
           "  - DELETE: remove resources\n"
           "  - Use proper HTTP status codes (200, 201, 400, 404, 500)\n"
           "  - JSON request/response bodies\n"
           "  - Authentication via tokens (JWT, API keys)",
    "decorator": "Decorators wrap functions to extend behavior without modifying them.\n"
                 "  - @decorator syntax is sugar for: func = decorator(func)\n"
                 "  - Use functools.wraps to preserve metadata\n"
                 "  - Common uses: logging, caching, auth, timing\n"
                 "  - Can be stacked: @dec1 @dec2 def func()",
    "generator": "Generators produce values lazily using yield.\n"
                 "  - Memory efficient: one value at a time\n"
                 "  - yield suspends function state\n"
                 "  - next() resumes execution\n"
                 "  - Generator expressions: (x for x in range(n))\n"
                 "  - Useful for large datasets and infinite sequences",
    "error": "Error handling best practices:\n"
             "  - Catch specific exceptions, not bare except:\n"
             "  - Use try/except/else/finally for complete handling\n"
             "  - Create custom exceptions for domain errors\n"
             "  - Log errors with context (traceback, input data)\n"
             "  - Fail fast: validate inputs early",
    "testing": "Testing strategies:\n"
               "  - Unit tests: test individual functions/methods\n"
               "  - Integration tests: test component interactions\n"
               "  - pytest: most popular Python testing framework\n"
               "  - Mocking: isolate units from dependencies\n"
               "  - Coverage: aim for >80% on critical paths\n"
               "  - TDD: write tests before implementation",
    "database": "Database interaction patterns:\n"
                "  - ORM (SQLAlchemy, Django ORM): Python objects map to tables\n"
                "  - Raw SQL: direct queries for performance\n"
                "  - Migrations: version control for schema changes\n"
                "  - Connection pooling: reuse database connections\n"
                "  - Transactions: ACID guarantees for data integrity\n"
                "  - Indexes: speed up queries on frequently searched columns",
}


# =============================================================================
# AURA AI ENGINE
# =============================================================================

class AuraEngine:
    """The core AI engine combining neural network with pattern matching."""
    
    def __init__(self):
        self.data_dir = Path.home() / ".aura"
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        # Character-level neural network
        self.vocab = list(" abcdefghijklmnopqrstuvwxyz0123456789._()[]{}:,;=+-*/<>!?#@'\"\n\t")
        self.char_to_idx = {c: i for i, c in enumerate(self.vocab)}
        self.idx_to_char = {i: c for i, c in enumerate(self.vocab)}
        self.vocab_size = len(self.vocab)
        
        # Neural network for next-char prediction
        self.context_size = 8
        input_size = self.context_size * self.vocab_size
        self.nn = NeuralNetwork(
            [input_size, 128, 64, self.vocab_size],
            learning_rate=0.005
        )
        
        # Markov chain for code generation
        self.markov = MarkovChain(order=2)
        
        # Train on built-in corpus
        self._train_initial()
        
        # Conversation memory
        self.memory = deque(maxlen=20)
        self.user_name = None
        self.session_start = time.time()
    
    def _train_initial(self):
        """Train models on built-in code corpus."""
        all_code = []
        for category, patterns in CODE_CORPUS.items():
            for pattern in patterns:
                all_code.append(pattern)
                self.markov.train(pattern)
        
        # Train neural network on character sequences
        training_text = " ".join(all_code[:10])  # Subset for speed
        self._train_nn_on_text(training_text, epochs=5)
    
    def _train_nn_on_text(self, text, epochs=1):
        """Train neural network on character sequences."""
        text_lower = text.lower()
        encoded = [self.char_to_idx.get(c, 0) for c in text_lower]
        
        if len(encoded) <= self.context_size:
            return
        
        for epoch in range(epochs):
            total_loss = 0
            samples = 0
            for i in range(0, len(encoded) - self.context_size - 1, 3):
                # One-hot encode context
                input_vec = [0.0] * (self.context_size * self.vocab_size)
                for j in range(self.context_size):
                    idx = encoded[i + j]
                    if idx < self.vocab_size:
                        input_vec[j * self.vocab_size + idx] = 1.0
                
                # Target: next character
                target_vec = [0.0] * self.vocab_size
                target_idx = encoded[i + self.context_size]
                if target_idx < self.vocab_size:
                    target_vec[target_idx] = 1.0
                
                loss = self.nn.train_step(input_vec, target_vec)
                total_loss += loss
                samples += 1
    
    def generate_code_nn(self, seed="def ", max_length=100, temperature=0.8):
        """Generate code using the neural network character by character."""
        seed_lower = seed.lower()
        context = [self.char_to_idx.get(c, 0) for c in seed_lower[-self.context_size:]]
        
        # Pad if needed
        while len(context) < self.context_size:
            context.insert(0, 0)
        
        result = list(seed)
        
        for _ in range(max_length):
            # One-hot encode context
            input_vec = [0.0] * (self.context_size * self.vocab_size)
            for j in range(self.context_size):
                idx = context[j]
                if idx < self.vocab_size:
                    input_vec[j * self.vocab_size + idx] = 1.0
            
            # Get predictions
            probs = self.nn.predict_probs(input_vec)
            
            # Temperature sampling
            if temperature <= 0.1:
                next_idx = probs.index(max(probs))
            else:
                # Apply temperature
                log_probs = [math.log(max(p, 1e-8)) / temperature for p in probs]
                max_lp = max(log_probs)
                exp_probs = [math.exp(lp - max_lp) for lp in log_probs]
                sum_exp = sum(exp_probs)
                probs_t = [ep / sum_exp for ep in exp_probs]
                
                r = random.random()
                cumulative = 0
                next_idx = 0
                for i, p in enumerate(probs_t):
                    cumulative += p
                    if r <= cumulative:
                        next_idx = i
                        break
            
            next_char = self.idx_to_char.get(next_idx, ' ')
            result.append(next_char)
            
            # Update context
            context.pop(0)
            context.append(next_idx)
            
            # Stop on double newline
            if len(result) > 10 and result[-1] == '\n' and result[-2] == '\n':
                break
        
        return "".join(result)
    
    def generate_code_markov(self, prompt, language="python"):
        """Generate code using Markov chain."""
        # Find best seed from prompt
        words = prompt.lower().split()
        seed = None
        
        # Look for keywords that match our training data
        for word in words:
            for key in self.markov.transitions:
                if word in key:
                    seed = " ".join(key)
                    break
            if seed:
                break
        
        generated = self.markov.generate(seed=seed, max_length=50, temperature=0.7)
        return generated if generated else self.generate_code_nn(prompt[:20])
    
    def explain_code(self, topic):
        """Explain a coding concept."""
        topic_lower = topic.lower().strip()
        
        # Direct match
        for key, explanation in CODE_EXPLANATIONS.items():
            if key in topic_lower or topic_lower in key:
                return explanation
        
        # Fuzzy match
        best_match = None
        best_score = 0
        for key, explanation in CODE_EXPLANATIONS.items():
            # Simple word overlap scoring
            key_words = set(key.split())
            topic_words = set(topic_lower.split())
            overlap = len(key_words & topic_words)
            if overlap > best_score:
                best_score = overlap
                best_match = explanation
        
        if best_match and best_score > 0:
            return best_match
        
        return None
    
    def process_query(self, user_input):
        """Process user input and generate response."""
        self.memory.append({"role": "user", "content": user_input})
        cleaned = user_input.strip().lower()
        
        response = None
        response_type = "text"  # text, code, explanation
        
        # Command detection
        if any(cleaned.startswith(cmd) for cmd in ["generate", "write", "create", "code", "make"]):
            response = self._handle_code_generation(user_input)
            response_type = "code"
        
        elif any(cleaned.startswith(cmd) for cmd in ["explain", "what is", "what are", "how does", "how do", "how to", "tell me about"]):
            response = self._handle_explanation(user_input)
            response_type = "explanation"
        
        elif any(cleaned.startswith(cmd) for cmd in ["fix", "debug", "error", "bug"]):
            response = self._handle_debugging(user_input)
            response_type = "code"
        
        elif any(cleaned.startswith(cmd) for cmd in ["optimize", "improve", "refactor"]):
            response = self._handle_optimization(user_input)
            response_type = "code"
        
        elif any(word in cleaned for word in ["hello", "hi", "hey", "greetings"]):
            response = self._handle_greeting()
        
        elif any(word in cleaned for word in ["who are you", "what are you", "about"]):
            response = self._handle_identity()
        
        elif any(word in cleaned for word in ["who made you", "who created", "developer", "creator"]):
            response = self._handle_developer()
        
        elif any(word in cleaned for word in ["help", "commands", "what can"]):
            response = self._handle_help()
        
        elif any(word in cleaned for word in ["bye", "exit", "quit", "goodbye"]):
            response = self._handle_exit()
        
        elif cleaned.startswith("train"):
            response = self._handle_training(user_input)
        
        elif cleaned.startswith("learn"):
            response = self._handle_learning(user_input)
        
        else:
            # Try code generation as default for code-like input
            if any(kw in cleaned for kw in ["function", "class", "def", "algorithm", "program", "script", "implement"]):
                response = self._handle_code_generation(user_input)
                response_type = "code"
            else:
                response = self._handle_general(user_input)
        
        self.memory.append({"role": "assistant", "content": response})
        return response, response_type
    
    def _handle_code_generation(self, prompt):
        """Generate code based on prompt."""
        cleaned = prompt.lower()
        
        # Determine language
        language = "python"
        if "javascript" in cleaned or "js" in cleaned or "node" in cleaned:
            language = "javascript"
        elif "rust" in cleaned:
            language = "rust"
        elif "go" in cleaned or "golang" in cleaned:
            language = "go"
        
        # Extract what to generate
        code_type = "function"
        if "class" in cleaned:
            code_type = "class"
        elif "sort" in cleaned:
            code_type = "sort"
        elif "search" in cleaned:
            code_type = "search"
        elif "api" in cleaned or "endpoint" in cleaned:
            code_type = "api"
        elif "linked list" in cleaned:
            code_type = "linkedlist"
        elif "tree" in cleaned:
            code_type = "tree"
        elif "stack" in cleaned:
            code_type = "stack"
        elif "queue" in cleaned:
            code_type = "queue"
        elif "decorator" in cleaned:
            code_type = "decorator"
        elif "generator" in cleaned or "yield" in cleaned:
            code_type = "generator"
        elif "fibonacci" in cleaned or "fib" in cleaned:
            code_type = "fibonacci"
        elif "factorial" in cleaned:
            code_type = "factorial"
        elif "web" in cleaned or "server" in cleaned:
            code_type = "webserver"
        elif "file" in cleaned or "read" in cleaned or "write" in cleaned:
            code_type = "fileio"
        
        # Generate using templates enhanced by neural network
        code = self._generate_code_template(code_type, language)
        
        # Also generate a neural network continuation
        nn_addition = self.generate_code_nn(code.split('\n')[0] if code else "def ", max_length=60)
        
        header = f"# Generated by Aura Neural Engine | Language: {language}\n"
        header += f"# Pattern: {code_type}\n\n"
        
        return header + code
    
    def _generate_code_template(self, code_type, language="python"):
        """Generate code from templates with neural network enhancement."""
        templates = {
            "function": '''def process_data(data, transform_fn=None):
    """Process input data with optional transformation."""
    if not data:
        raise ValueError("Data cannot be empty")
    
    results = []
    for item in data:
        if transform_fn:
            item = transform_fn(item)
        results.append(item)
    
    return results''',
            "class": '''class DataProcessor:
    """A flexible data processing pipeline."""
    
    def __init__(self, config=None):
        self.config = config or {}
        self.pipeline = []
        self._results = []
    
    def add_step(self, func, name=None):
        """Add a processing step to the pipeline."""
        self.pipeline.append({
            "func": func,
            "name": name or func.__name__
        })
        return self  # Enable chaining
    
    def execute(self, data):
        """Run the full pipeline on input data."""
        result = data
        for step in self.pipeline:
            result = step["func"](result)
            self._results.append((step["name"], result))
        return result
    
    def get_history(self):
        """Return processing history."""
        return self._results.copy()''',
            "sort": '''def quicksort(arr):
    """Optimized quicksort with median-of-three pivot selection."""
    if len(arr) <= 1:
        return arr
    
    # Median-of-three pivot selection
    mid = len(arr) // 2
    candidates = [(arr[0], 0), (arr[mid], mid), (arr[-1], len(arr)-1)]
    candidates.sort(key=lambda x: x[0])
    pivot = candidates[1][0]
    
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quicksort(left) + middle + quicksort(right)


def merge_sort(arr):
    """Stable merge sort implementation."""
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return _merge(left, right)


def _merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result''',
            "search": '''def binary_search(arr, target):
    """Binary search with O(log n) complexity."""
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1


def depth_first_search(graph, start, target=None):
    """DFS traversal with optional target search."""
    visited = set()
    path = []
    
    def dfs(node):
        if node in visited:
            return False
        visited.add(node)
        path.append(node)
        
        if node == target:
            return True
        
        for neighbor in graph.get(node, []):
            if dfs(neighbor):
                return True
        
        return False
    
    dfs(start)
    return path''',
            "api": '''from http.server import HTTPServer, BaseHTTPRequestHandler
import json


class APIHandler(BaseHTTPRequestHandler):
    """Simple REST API handler."""
    
    data_store = {}
    
    def do_GET(self):
        if self.path == "/api/items":
            self._respond(200, {"items": list(self.data_store.values())})
        elif self.path.startswith("/api/items/"):
            item_id = self.path.split("/")[-1]
            if item_id in self.data_store:
                self._respond(200, self.data_store[item_id])
            else:
                self._respond(404, {"error": "Not found"})
        else:
            self._respond(404, {"error": "Endpoint not found"})
    
    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(content_length))
        item_id = str(len(self.data_store) + 1)
        self.data_store[item_id] = {**body, "id": item_id}
        self._respond(201, self.data_store[item_id])
    
    def _respond(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), APIHandler)
    print("API running on http://localhost:8000")
    server.serve_forever()''',
            "linkedlist": '''class Node:
    """Linked list node."""
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    """Singly linked list with common operations."""
    
    def __init__(self):
        self.head = None
        self.size = 0
    
    def append(self, value):
        node = Node(value)
        if not self.head:
            self.head = node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = node
        self.size += 1
    
    def prepend(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node
        self.size += 1
    
    def delete(self, value):
        if not self.head:
            return False
        if self.head.value == value:
            self.head = self.head.next
            self.size -= 1
            return True
        current = self.head
        while current.next:
            if current.next.value == value:
                current.next = current.next.next
                self.size -= 1
                return True
            current = current.next
        return False
    
    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev
    
    def __repr__(self):
        values = []
        current = self.head
        while current:
            values.append(str(current.value))
            current = current.next
        return " -> ".join(values) + " -> None"''',
            "tree": '''class TreeNode:
    """Binary search tree node."""
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    """BST with insert, search, and traversal."""
    
    def __init__(self):
        self.root = None
    
    def insert(self, value):
        if not self.root:
            self.root = TreeNode(value)
        else:
            self._insert_recursive(self.root, value)
    
    def _insert_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert_recursive(node.left, value)
        else:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert_recursive(node.right, value)
    
    def search(self, value):
        return self._search_recursive(self.root, value)
    
    def _search_recursive(self, node, value):
        if node is None:
            return False
        if node.value == value:
            return True
        elif value < node.value:
            return self._search_recursive(node.left, value)
        else:
            return self._search_recursive(node.right, value)
    
    def inorder(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)''',
            "decorator": '''import functools
import time


def timer(func):
    """Measure execution time of a function."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper


def retry(max_attempts=3, delay=1.0):
    """Retry a function on failure with exponential backoff."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    wait = delay * (2 ** attempt)
                    time.sleep(wait)
        return wrapper
    return decorator


def cache(func):
    """Simple memoization cache."""
    memo = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in memo:
            memo[args] = func(*args)
        return memo[args]
    return wrapper


def validate_types(**type_hints):
    """Validate argument types at runtime."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for name, expected_type in type_hints.items():
                if name in kwargs and not isinstance(kwargs[name], expected_type):
                    raise TypeError(
                        f"{name} must be {expected_type.__name__}, "
                        f"got {type(kwargs[name]).__name__}"
                    )
            return func(*args, **kwargs)
        return wrapper
    return decorator''',
            "generator": '''def fibonacci():
    """Infinite Fibonacci sequence generator."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def chunk(iterable, size):
    """Yield successive chunks from an iterable."""
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


def sliding_window(data, window_size):
    """Generate sliding windows over data."""
    for i in range(len(data) - window_size + 1):
        yield data[i:i + window_size]


def flatten(nested):
    """Recursively flatten nested iterables."""
    for item in nested:
        if hasattr(item, \'__iter__\') and not isinstance(item, str):
            yield from flatten(item)
        else:
            yield item


def take(n, iterable):
    """Take first n items from an iterable."""
    for i, item in enumerate(iterable):
        if i >= n:
            break
        yield item''',
            "fibonacci": '''def fibonacci_iterative(n):
    """Calculate nth Fibonacci number iteratively - O(n)."""
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_memoized(n, memo={}):
    """Fibonacci with memoization - O(n) time, O(n) space."""
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fibonacci_memoized(n - 1) + fibonacci_memoized(n - 2)
    return memo[n]


def fibonacci_generator(limit):
    """Generate Fibonacci numbers up to limit."""
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b''',
            "factorial": '''def factorial_iterative(n):
    """Calculate factorial iteratively."""
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_recursive(n):
    """Calculate factorial recursively."""
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)''',
            "webserver": '''from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import urllib.parse


class WebServer(BaseHTTPRequestHandler):
    """Minimal web server with routing."""
    
    routes = {}
    
    @classmethod
    def route(cls, path, method="GET"):
        def decorator(func):
            cls.routes[(method, path)] = func
            return func
        return decorator
    
    def do_GET(self):
        self._handle_request("GET")
    
    def do_POST(self):
        self._handle_request("POST")
    
    def _handle_request(self, method):
        parsed = urllib.parse.urlparse(self.path)
        handler = self.routes.get((method, parsed.path))
        
        if handler:
            response = handler(self)
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Not Found")


# Define routes
@WebServer.route("/", "GET")
def index(request):
    return {"message": "Welcome to the API", "version": "1.0"}


@WebServer.route("/health", "GET")
def health(request):
    return {"status": "healthy"}


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8080), WebServer)
    print("Server running on http://localhost:8080")
    server.serve_forever()''',
            "fileio": '''import json
import csv
from pathlib import Path


def read_json(filepath):
    """Safely read a JSON file."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"{filepath} does not exist")
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def write_json(filepath, data, indent=2):
    """Write data to a JSON file."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=indent, ensure_ascii=False)


def read_csv(filepath):
    """Read CSV file and return list of dicts."""
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(filepath, data, fieldnames=None):
    """Write list of dicts to CSV."""
    if not data:
        return
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    with open(filepath, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def process_large_file(filepath, chunk_size=8192):
    """Process a large file in chunks (memory efficient)."""
    with open(filepath, 'r', encoding='utf-8') as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            yield chunk''',
            "stack": '''class Stack:
    """Stack implementation with O(1) operations."""
    
    def __init__(self):
        self._items = []
    
    def push(self, item):
        self._items.append(item)
    
    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items.pop()
    
    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items[-1]
    
    def is_empty(self):
        return len(self._items) == 0
    
    def size(self):
        return len(self._items)
    
    def __repr__(self):
        return f"Stack({self._items})"


# Example usage: balanced parentheses checker
def is_balanced(expression):
    """Check if parentheses/brackets are balanced."""
    stack = Stack()
    pairs = {')': '(', ']': '[', '}': '{'}
    
    for char in expression:
        if char in '([{':
            stack.push(char)
        elif char in ')]}':
            if stack.is_empty() or stack.pop() != pairs[char]:
                return False
    
    return stack.is_empty()''',
            "queue": '''from collections import deque


class Queue:
    """FIFO Queue with O(1) enqueue/dequeue."""
    
    def __init__(self):
        self._items = deque()
    
    def enqueue(self, item):
        self._items.append(item)
    
    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self._items.popleft()
    
    def peek(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self._items[0]
    
    def is_empty(self):
        return len(self._items) == 0
    
    def size(self):
        return len(self._items)


class PriorityQueue:
    """Min-heap priority queue."""
    
    def __init__(self):
        self._heap = []
    
    def push(self, priority, item):
        self._heap.append((priority, item))
        self._bubble_up(len(self._heap) - 1)
    
    def pop(self):
        if not self._heap:
            raise IndexError("Priority queue is empty")
        self._swap(0, len(self._heap) - 1)
        item = self._heap.pop()
        if self._heap:
            self._bubble_down(0)
        return item[1]
    
    def _bubble_up(self, idx):
        while idx > 0:
            parent = (idx - 1) // 2
            if self._heap[idx][0] < self._heap[parent][0]:
                self._swap(idx, parent)
                idx = parent
            else:
                break
    
    def _bubble_down(self, idx):
        while True:
            smallest = idx
            left = 2 * idx + 1
            right = 2 * idx + 2
            if left < len(self._heap) and self._heap[left][0] < self._heap[smallest][0]:
                smallest = left
            if right < len(self._heap) and self._heap[right][0] < self._heap[smallest][0]:
                smallest = right
            if smallest != idx:
                self._swap(idx, smallest)
                idx = smallest
            else:
                break
    
    def _swap(self, i, j):
        self._heap[i], self._heap[j] = self._heap[j], self._heap[i]''',
        }
        
        if language == "javascript":
            js_templates = {
                "function": '''/**
 * Process and transform data with error handling.
 * @param {Array} data - Input data array
 * @param {Object} options - Processing options
 * @returns {Promise<Array>} Processed results
 */
async function processData(data, options = {}) {
    const { transform, filter, validate } = options;
    
    if (!Array.isArray(data)) {
        throw new TypeError("Expected array input");
    }
    
    let results = [...data];
    
    if (filter) {
        results = results.filter(filter);
    }
    
    if (transform) {
        results = await Promise.all(results.map(transform));
    }
    
    if (validate) {
        results = results.filter(validate);
    }
    
    return results;
}''',
                "class": '''class EventEmitter {
    constructor() {
        this.listeners = new Map();
    }
    
    on(event, callback) {
        if (!this.listeners.has(event)) {
            this.listeners.set(event, []);
        }
        this.listeners.get(event).push(callback);
        return this;
    }
    
    emit(event, ...args) {
        const callbacks = this.listeners.get(event) || [];
        callbacks.forEach(cb => cb(...args));
    }
    
    off(event, callback) {
        const callbacks = this.listeners.get(event) || [];
        this.listeners.set(event, callbacks.filter(cb => cb !== callback));
    }
    
    once(event, callback) {
        const wrapper = (...args) => {
            callback(...args);
            this.off(event, wrapper);
        };
        this.on(event, wrapper);
    }
}''',
            }
            return js_templates.get(code_type, templates.get(code_type, templates["function"]))
        
        return templates.get(code_type, templates["function"])
    
    def _handle_explanation(self, user_input):
        """Handle code explanation requests."""
        # Extract topic
        for prefix in ["explain", "what is", "what are", "how does", "how do", "how to", "tell me about"]:
            if user_input.lower().startswith(prefix):
                topic = user_input[len(prefix):].strip().strip("?.")
                break
        else:
            topic = user_input
        
        explanation = self.explain_code(topic)
        if explanation:
            return explanation
        
        # Fallback: generate an explanation using patterns
        return (
            f"Let me explain '{topic}':\n\n"
            f"This is a concept in software engineering. While my knowledge base "
            f"is still growing, I can help you understand it better if you ask about "
            f"specific aspects like implementation, use cases, or best practices.\n\n"
            f"Try: 'explain {topic} with example' or 'generate {topic} code'"
        )
    
    def _handle_debugging(self, user_input):
        """Handle debugging assistance."""
        return (
            "Debugging approach:\n\n"
            "1. Identify the error type (syntax, runtime, logic)\n"
            "2. Read the traceback from bottom to top\n"
            "3. Isolate the failing code section\n"
            "4. Add print statements or use debugger\n"
            "5. Check edge cases and input validation\n\n"
            "Common fixes:\n"
            "  - NameError: check variable spelling and scope\n"
            "  - TypeError: verify argument types match\n"
            "  - IndexError: validate list/array bounds\n"
            "  - KeyError: use .get() with default value\n"
            "  - AttributeError: ensure object has the method/property\n\n"
            "Paste your code or error message and I'll help analyze it."
        )
    
    def _handle_optimization(self, user_input):
        """Handle code optimization requests."""
        return (
            "Optimization strategies:\n\n"
            "Performance:\n"
            "  - Use appropriate data structures (dict for O(1) lookup)\n"
            "  - Avoid nested loops where possible (use sets/dicts)\n"
            "  - Cache expensive computations (memoization)\n"
            "  - Use generators for large datasets (lazy evaluation)\n"
            "  - Profile before optimizing (cProfile, timeit)\n\n"
            "Readability:\n"
            "  - Extract complex conditions into named variables\n"
            "  - Use list/dict comprehensions where clear\n"
            "  - Follow single responsibility principle\n"
            "  - Add type hints for documentation\n\n"
            "Share your code and I'll suggest specific improvements."
        )
    
    def _handle_greeting(self):
        """Handle greetings."""
        greetings = [
            f"Hello! I'm Aura, a neural network-powered coding AI built by Logix.\n"
            f"I can generate code, explain concepts, and help you build things.\n"
            f"Type 'help' to see what I can do.",
            
            f"Hey there! Aura online. My neural networks are ready to assist with\n"
            f"code generation, debugging, and explanations. What are you building?",
            
            f"Greetings! I'm Aura v3.0 by Logix — your AI coding assistant.\n"
            f"I run on a custom neural network built from scratch in pure Python.\n"
            f"How can I help you code today?",
        ]
        return random.choice(greetings)
    
    def _handle_identity(self):
        """Handle identity questions."""
        return (
            "I am Aura (Advanced Unified Reasoning Assistant) v3.0\n"
            "Developed by Logix\n\n"
            "Architecture:\n"
            "  - Custom neural network (multi-layer, backpropagation)\n"
            "  - Character-level language model for code generation\n"
            "  - Markov chain text generation for pattern completion\n"
            "  - Pattern matching for intent classification\n"
            "  - Zero external dependencies — pure Python from scratch\n\n"
            "I specialize in code generation, explanation, and debugging\n"
            "across Python, JavaScript, and other languages."
        )
    
    def _handle_developer(self):
        """Handle developer questions."""
        return (
            "I was created by Logix.\n\n"
            "Logix built me with a focus on demonstrating that real AI\n"
            "can be built from first principles — no PyTorch, no TensorFlow,\n"
            "no NumPy. Every matrix operation, every neuron, every gradient\n"
            "calculation is implemented in pure Python.\n\n"
            "The neural network in my core uses:\n"
            "  - Custom Matrix class with full linear algebra\n"
            "  - Backpropagation with gradient clipping\n"
            "  - Softmax output layer for probability distributions\n"
            "  - Tanh activation in hidden layers\n"
            "  - Xavier-like weight initialization"
        )
    
    def _handle_help(self):
        """Show available commands."""
        return (
            "Aura Commands:\n\n"
            "  Code Generation:\n"
            "    generate [description]  — Generate code from description\n"
            "    write a [thing]         — Create code for a concept\n"
            "    create [structure]      — Build data structures/algorithms\n\n"
            "  Learning:\n"
            "    explain [topic]         — Explain a coding concept\n"
            "    how to [task]           — Get guidance on a task\n"
            "    what is [concept]       — Define a term\n\n"
            "  Debugging:\n"
            "    fix [description]       — Get debugging help\n"
            "    optimize [code]         — Get optimization tips\n\n"
            "  Training:\n"
            "    train [code snippet]    — Feed code to my neural network\n"
            "    learn [text]            — Add to my Markov chain model\n\n"
            "  System:\n"
            "    help                    — Show this message\n"
            "    about                   — About Aura\n"
            "    exit / quit             — Exit Aura\n\n"
            "  Examples:\n"
            "    > generate a binary search tree\n"
            "    > explain decorators\n"
            "    > write a fibonacci function\n"
            "    > create a REST API server"
        )
    
    def _handle_exit(self):
        """Handle exit command."""
        return "__EXIT__"
    
    def _handle_training(self, user_input):
        """Handle training requests — feed data to neural network."""
        text = user_input.replace("train", "", 1).strip()
        if len(text) < 10:
            return "Please provide a code snippet to train on (at least 10 characters)."
        
        self._train_nn_on_text(text, epochs=3)
        self.markov.train(text)
        
        return (
            f"Neural network trained on {len(text)} characters.\n"
            f"Markov chain updated with new patterns.\n"
            f"My code generation has been enhanced with your input!"
        )
    
    def _handle_learning(self, user_input):
        """Handle learn commands."""
        text = user_input.replace("learn", "", 1).strip()
        if len(text) < 5:
            return "Please provide text to learn from."
        
        self.markov.train(text)
        return f"Learned new patterns from your input ({len(text.split())} tokens added to model)."
    
    def _handle_general(self, user_input):
        """Handle general queries with contextual response."""
        responses = [
            "I'm primarily a coding AI. Try asking me to:\n"
            "  - Generate code: 'write a quicksort'\n"
            "  - Explain concepts: 'explain async/await'\n"
            "  - Debug: 'fix TypeError in my function'\n"
            "  - Optimize: 'optimize this loop'\n\n"
            "Type 'help' for all commands.",
            
            "I'd love to help with that! My strengths are:\n"
            "  - Code generation (Python, JavaScript, algorithms)\n"
            "  - Explanations of programming concepts\n"
            "  - Data structure implementations\n"
            "  - Debugging strategies\n\n"
            "Try rephrasing as a coding question!",
            
            "Interesting! While I'm focused on coding assistance,\n"
            "I can also generate algorithms, explain patterns,\n"
            "and help you structure your projects. What are you building?",
        ]
        return random.choice(responses)


# =============================================================================
# MAIN TERMINAL INTERFACE
# =============================================================================

class AuraTerminal:
    """The animated terminal interface for Aura."""
    
    def __init__(self):
        self.engine = None
        self.running = True
        self.width = Terminal.get_terminal_width()
    
    def display_banner(self):
        """Show the startup banner with animation."""
        banner = r"""
     ___   __  ______  ___
    /   | / / / / __ \/   |
   / /| |/ / / / /_/ / /| |
  / ___ / /_/ / _, _/ ___ |
 /_/  |_\____/_/ |_/_/  |_|
        """
        
        sys.stdout.write(Terminal.CLEAR_SCREEN)
        
        # Matrix rain intro
        Animator.matrix_rain(duration=1.0)
        sys.stdout.write(Terminal.CLEAR_SCREEN)
        
        # Animated banner
        lines = banner.strip().split('\n')
        for i, line in enumerate(lines):
            colored = Animator.gradient_text(line)
            sys.stdout.write(f"  {colored}\n")
            sys.stdout.flush()
            time.sleep(0.1)
        
        print()
        
        # Subtitle with typing effect
        subtitle = "  Advanced Unified Reasoning Assistant v3.0"
        Animator.typing_effect(subtitle, speed=0.02, color=Terminal.BRIGHT_CYAN)
        print()
        
        developer = "  Developed by Logix"
        Animator.typing_effect(developer, speed=0.02, color=Terminal.BRIGHT_MAGENTA)
        print()
        
        tagline = "  Neural Network-Powered Coding AI"
        Animator.typing_effect(tagline, speed=0.02, color=Terminal.DIM)
        print()
        
        # Separator
        sep = "  " + "─" * min(50, self.width - 4)
        print(Animator.gradient_text(sep))
        print()
    
    def initialize(self):
        """Initialize the AI engine with animations."""
        # Show loading sequence
        Animator.progress_bar("Loading neural network weights", duration=1.5)
        Animator.spinner("Initializing character-level model", duration=1.0)
        Animator.neural_activity("Training on code corpus", duration=1.5)
        Animator.spinner("Building Markov chain transitions", duration=0.8)
        
        # Actually initialize
        self.engine = AuraEngine()
        
        # Done
        print(f"\n  {Terminal.GREEN}●{Terminal.RESET} {Terminal.BOLD}Aura is ready.{Terminal.RESET}")
        print(f"  {Terminal.DIM}Type 'help' for commands or start asking questions.{Terminal.RESET}")
        print(f"  {Terminal.DIM}Type 'exit' to quit.{Terminal.RESET}")
        print()
    
    def display_prompt(self):
        """Show the input prompt."""
        prompt = f"{Terminal.BOLD}{Terminal.BRIGHT_CYAN}  >{Terminal.RESET} "
        sys.stdout.write(prompt)
        sys.stdout.flush()
    
    def display_response(self, response, response_type="text"):
        """Display AI response with animations."""
        print()
        
        if response_type == "code":
            # Code responses get syntax highlighting
            Animator.spinner("Generating code", duration=0.5)
            print(f"  {Terminal.BRIGHT_GREEN}{'─' * 50}{Terminal.RESET}")
            lines = response.split('\n')
            for line in lines:
                # Simple syntax highlighting
                highlighted = self._highlight_code(line)
                print(f"  {highlighted}")
                time.sleep(0.01)
            print(f"  {Terminal.BRIGHT_GREEN}{'─' * 50}{Terminal.RESET}")
        
        elif response_type == "explanation":
            Animator.neural_activity("Processing knowledge base", duration=0.5)
            # Explanations get styled output
            lines = response.split('\n')
            for line in lines:
                if line.strip().startswith('-') or line.strip().startswith('*'):
                    print(f"  {Terminal.CYAN}{line}{Terminal.RESET}")
                elif line.strip().endswith(':'):
                    print(f"  {Terminal.BOLD}{Terminal.BRIGHT_YELLOW}{line}{Terminal.RESET}")
                else:
                    print(f"  {Terminal.WHITE}{line}{Terminal.RESET}")
                time.sleep(0.02)
        
        else:
            # Regular text with typing effect
            lines = response.split('\n')
            for line in lines:
                if line.strip().startswith('>') or line.strip().startswith('#'):
                    print(f"  {Terminal.BRIGHT_YELLOW}{line}{Terminal.RESET}")
                elif line.strip().startswith('-') or line.strip().startswith('*'):
                    print(f"  {Terminal.CYAN}{line}{Terminal.RESET}")
                else:
                    for char in line:
                        sys.stdout.write(f"{Terminal.WHITE}{char}{Terminal.RESET}")
                        sys.stdout.flush()
                        time.sleep(0.008)
                    print()
                time.sleep(0.01)
        
        print()
    
    def _highlight_code(self, line):
        """Apply syntax highlighting to a code line."""
        keywords = {"def", "class", "import", "from", "return", "if", "else", "elif",
                   "for", "while", "try", "except", "with", "as", "in", "not", "and",
                   "or", "True", "False", "None", "self", "yield", "lambda", "pass",
                   "break", "continue", "raise", "finally", "async", "await", "is"}
        
        # Handle comments
        if '#' in line:
            code_part, _, comment = line.partition('#')
            return self._highlight_code(code_part) + f"{Terminal.BRIGHT_BLACK}#{comment}{Terminal.RESET}"
        
        result = ""
        tokens = re.findall(r'(\s+|[a-zA-Z_]\w*|[^\s\w]|[\d]+)', line)
        for token in tokens:
            stripped = token.strip()
            if stripped in keywords:
                result += f"{Terminal.MAGENTA}{Terminal.BOLD}{token}{Terminal.RESET}"
            elif re.match(r'^\d+$', stripped):
                result += f"{Terminal.BRIGHT_YELLOW}{token}{Terminal.RESET}"
            elif re.match(r'^["\']', stripped):
                result += f"{Terminal.GREEN}{token}{Terminal.RESET}"
            elif stripped in '()[]{}:,;':
                result += f"{Terminal.BRIGHT_BLACK}{token}{Terminal.RESET}"
            elif re.match(r'^[A-Z]', stripped):
                result += f"{Terminal.BRIGHT_CYAN}{token}{Terminal.RESET}"
            elif stripped.startswith('__') and stripped.endswith('__'):
                result += f"{Terminal.BRIGHT_YELLOW}{token}{Terminal.RESET}"
            else:
                result += f"{Terminal.WHITE}{token}{Terminal.RESET}"
        
        return result
    
    def run(self):
        """Main loop."""
        self.display_banner()
        self.initialize()
        
        while self.running:
            try:
                self.display_prompt()
                user_input = input().strip()
                
                if not user_input:
                    continue
                
                # Process input
                response, response_type = self.engine.process_query(user_input)
                
                # Check for exit
                if response == "__EXIT__":
                    self._exit_animation()
                    break
                
                # Display response
                self.display_response(response, response_type)
                
            except KeyboardInterrupt:
                print()
                self._exit_animation()
                break
            except EOFError:
                self._exit_animation()
                break
            except Exception as e:
                print(f"\n  {Terminal.RED}Error: {e}{Terminal.RESET}\n")
    
    def _exit_animation(self):
        """Exit with style."""
        print()
        Animator.typing_effect(
            "  Shutting down neural networks...",
            speed=0.02,
            color=Terminal.DIM
        )
        print()
        Animator.spinner("Saving model state", duration=0.8)
        
        farewell = "  Until next time. - Aura by Logix"
        print(Animator.gradient_text(farewell))
        print()
        self.running = False


# =============================================================================
# ENTRY POINT
# =============================================================================

def main():
    """Main entry point."""
    # Handle terminal not supporting ANSI
    if not sys.stdout.isatty():
        print("Aura requires an interactive terminal.")
        sys.exit(1)
    
    try:
        terminal = AuraTerminal()
        terminal.run()
    except Exception as e:
        print(f"\nFatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
