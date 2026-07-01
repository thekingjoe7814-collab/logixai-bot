#!/usr/bin/env python3
"""
=============================================================================
    AURA - Advanced Unified Reasoning Assistant
    Developed by Logix
    Version 2.0.0
=============================================================================

A sophisticated AI assistant built entirely in Python with no external
dependencies. Features include:
    - Advanced natural language understanding with pattern matching
    - Context-aware conversation memory
    - Sentiment analysis engine
    - Knowledge base with learning capabilities
    - Task management system
    - Mathematical expression evaluation
    - System information retrieval
    - Personality engine with dynamic responses
    - Modern tkinter GUI with themes and animations

Copyright (c) 2026 Logix. All rights reserved.
=============================================================================
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import time
import random
import re
import math
import os
import sys
import json
import datetime
import hashlib
import platform
import subprocess
import collections
import functools
import string
import textwrap
from pathlib import Path


# =============================================================================
# CONFIGURATION
# =============================================================================

class Config:
    """Global configuration for Aura."""
    APP_NAME = "Aura"
    APP_VERSION = "2.0.0"
    DEVELOPER = "Logix"
    WINDOW_TITLE = f"{APP_NAME} v{APP_VERSION} - Developed by {DEVELOPER}"
    WINDOW_WIDTH = 1100
    WINDOW_HEIGHT = 750
    MIN_WIDTH = 800
    MIN_HEIGHT = 600
    
    # File paths
    DATA_DIR = Path.home() / ".aura"
    MEMORY_FILE = DATA_DIR / "memory.json"
    KNOWLEDGE_FILE = DATA_DIR / "knowledge.json"
    SETTINGS_FILE = DATA_DIR / "settings.json"
    LOG_FILE = DATA_DIR / "conversation_log.json"
    
    # Typing simulation
    TYPING_SPEED_MIN = 0.02
    TYPING_SPEED_MAX = 0.05
    
    # Response generation
    MAX_CONTEXT_HISTORY = 50
    LEARNING_THRESHOLD = 3


# =============================================================================
# COLOR THEMES
# =============================================================================

class Themes:
    """Color themes for the GUI."""
    
    DARK = {
        "name": "Dark",
        "bg_primary": "#1a1a2e",
        "bg_secondary": "#16213e",
        "bg_tertiary": "#0f3460",
        "bg_input": "#1e2a4a",
        "fg_primary": "#e8e8e8",
        "fg_secondary": "#a8b2d1",
        "fg_accent": "#64ffda",
        "fg_user": "#82aaff",
        "fg_bot": "#c792ea",
        "fg_system": "#ffcb6b",
        "fg_error": "#ff5370",
        "border": "#233554",
        "button_bg": "#0f3460",
        "button_hover": "#1a4a7a",
        "button_active": "#64ffda",
        "scrollbar": "#233554",
        "highlight": "#1e3a5f",
    }
    
    LIGHT = {
        "name": "Light",
        "bg_primary": "#f8f9fa",
        "bg_secondary": "#ffffff",
        "bg_tertiary": "#e9ecef",
        "bg_input": "#ffffff",
        "fg_primary": "#212529",
        "fg_secondary": "#495057",
        "fg_accent": "#0066cc",
        "fg_user": "#0066cc",
        "fg_bot": "#6f42c1",
        "fg_system": "#856404",
        "fg_error": "#dc3545",
        "border": "#dee2e6",
        "button_bg": "#0066cc",
        "button_hover": "#0052a3",
        "button_active": "#003d7a",
        "scrollbar": "#ced4da",
        "highlight": "#e3f2fd",
    }
    
    CYBERPUNK = {
        "name": "Cyberpunk",
        "bg_primary": "#0d0221",
        "bg_secondary": "#1a0533",
        "bg_tertiary": "#2d0a4e",
        "bg_input": "#1a0533",
        "fg_primary": "#ff00ff",
        "fg_secondary": "#00ffff",
        "fg_accent": "#ff6600",
        "fg_user": "#00ffff",
        "fg_bot": "#ff00ff",
        "fg_system": "#ffff00",
        "fg_error": "#ff0000",
        "border": "#4a0e78",
        "button_bg": "#4a0e78",
        "button_hover": "#6b14a8",
        "button_active": "#ff6600",
        "scrollbar": "#4a0e78",
        "highlight": "#2d0a4e",
    }
    
    OCEAN = {
        "name": "Ocean",
        "bg_primary": "#0a192f",
        "bg_secondary": "#112240",
        "bg_tertiary": "#1d3557",
        "bg_input": "#112240",
        "fg_primary": "#ccd6f6",
        "fg_secondary": "#8892b0",
        "fg_accent": "#64ffda",
        "fg_user": "#57cbff",
        "fg_bot": "#7ee8fa",
        "fg_system": "#ffd700",
        "fg_error": "#ff6b6b",
        "border": "#1d3557",
        "button_bg": "#1d3557",
        "button_hover": "#264773",
        "button_active": "#64ffda",
        "scrollbar": "#1d3557",
        "highlight": "#172a45",
    }
    
    ALL_THEMES = {
        "dark": DARK,
        "light": LIGHT,
        "cyberpunk": CYBERPUNK,
        "ocean": OCEAN,
    }


# =============================================================================
# SENTIMENT ANALYSIS ENGINE
# =============================================================================

class SentimentAnalyzer:
    """Rule-based sentiment analysis engine."""
    
    POSITIVE_WORDS = {
        "good", "great", "excellent", "amazing", "wonderful", "fantastic",
        "awesome", "brilliant", "outstanding", "superb", "love", "happy",
        "glad", "pleased", "delighted", "thrilled", "excited", "enjoy",
        "perfect", "beautiful", "best", "magnificent", "incredible",
        "terrific", "marvelous", "splendid", "glorious", "fabulous",
        "nice", "cool", "fun", "interesting", "helpful", "thank", "thanks",
    }
    
    NEGATIVE_WORDS = {
        "bad", "terrible", "awful", "horrible", "worst", "hate", "angry",
        "sad", "upset", "disappointed", "frustrated", "annoyed", "boring",
        "ugly", "stupid", "dumb", "useless", "broken", "wrong", "error",
        "fail", "failed", "failure", "problem", "issue", "bug", "suck",
        "sucks", "pathetic", "disgusting", "miserable", "depressed",
        "worried", "anxious", "stressed", "confused", "lost", "stuck",
    }
    
    INTENSIFIERS = {
        "very", "really", "extremely", "incredibly", "absolutely",
        "totally", "completely", "utterly", "highly", "so", "super",
    }
    
    NEGATORS = {
        "not", "no", "never", "neither", "nobody", "nothing",
        "nowhere", "nor", "cannot", "can't", "won't", "don't",
        "doesn't", "isn't", "aren't", "wasn't", "weren't",
    }
    
    @classmethod
    def analyze(cls, text):
        """Analyze sentiment of text. Returns score from -1.0 to 1.0."""
        words = text.lower().split()
        score = 0.0
        intensity = 1.0
        negate = False
        
        for i, word in enumerate(words):
            word = word.strip(string.punctuation)
            
            if word in cls.NEGATORS:
                negate = True
                continue
            
            if word in cls.INTENSIFIERS:
                intensity = 1.5
                continue
            
            if word in cls.POSITIVE_WORDS:
                s = 1.0 * intensity
                score += -s if negate else s
                negate = False
                intensity = 1.0
            elif word in cls.NEGATIVE_WORDS:
                s = -1.0 * intensity
                score += -s if negate else s
                negate = False
                intensity = 1.0
            else:
                negate = False
                intensity = 1.0
        
        # Normalize to [-1, 1]
        if abs(score) > 0:
            score = max(-1.0, min(1.0, score / max(len(words) * 0.3, 1)))
        
        return score
    
    @classmethod
    def get_mood(cls, score):
        """Convert sentiment score to mood label."""
        if score > 0.5:
            return "very positive"
        elif score > 0.2:
            return "positive"
        elif score > -0.2:
            return "neutral"
        elif score > -0.5:
            return "negative"
        else:
            return "very negative"


# =============================================================================
# KNOWLEDGE BASE
# =============================================================================

class KnowledgeBase:
    """Stores and retrieves knowledge for contextual responses."""
    
    def __init__(self):
        self.facts = {
            "science": {
                "physics": [
                    "The speed of light in a vacuum is approximately 299,792,458 meters per second.",
                    "E=mc^2 describes the relationship between energy and mass.",
                    "Quantum mechanics governs behavior at the atomic and subatomic scale.",
                    "The Standard Model describes fundamental particles and forces.",
                    "General relativity describes gravity as curvature of spacetime.",
                    "The Heisenberg Uncertainty Principle states you cannot simultaneously know both the exact position and momentum of a particle.",
                    "Dark matter makes up approximately 27% of the universe.",
                    "Dark energy accounts for roughly 68% of the universe's total energy.",
                ],
                "biology": [
                    "DNA contains the genetic instructions for all known living organisms.",
                    "The human body contains approximately 37.2 trillion cells.",
                    "Mitochondria are the powerhouses of the cell, producing ATP.",
                    "CRISPR-Cas9 allows precise editing of genetic material.",
                    "The human genome contains approximately 20,000-25,000 protein-coding genes.",
                    "Neurons communicate through electrical and chemical signals.",
                ],
                "chemistry": [
                    "The periodic table organizes elements by atomic number.",
                    "Water (H2O) is composed of two hydrogen atoms and one oxygen atom.",
                    "Chemical bonds form when atoms share or transfer electrons.",
                    "Catalysts speed up reactions without being consumed.",
                    "pH measures the acidity or basicity of a solution on a 0-14 scale.",
                ],
            },
            "technology": {
                "programming": [
                    "Python was created by Guido van Rossum and first released in 1991.",
                    "Object-oriented programming organizes code into objects with properties and methods.",
                    "Algorithms are step-by-step procedures for solving problems.",
                    "Big O notation describes the performance characteristics of algorithms.",
                    "Version control systems like Git track changes in source code.",
                    "Machine learning enables systems to learn from data without explicit programming.",
                ],
                "computing": [
                    "Moore's Law predicted transistor density doubling approximately every two years.",
                    "The internet was originally developed as ARPANET in the 1960s.",
                    "Quantum computing uses qubits which can exist in superposition.",
                    "Cloud computing provides on-demand computing resources over the internet.",
                    "Artificial neural networks are inspired by biological neural networks.",
                ],
                "ai": [
                    "Artificial Intelligence aims to create systems that can perform tasks requiring human intelligence.",
                    "Machine learning is a subset of AI focused on learning from data.",
                    "Deep learning uses neural networks with multiple layers.",
                    "Natural Language Processing enables machines to understand human language.",
                    "Reinforcement learning trains agents through rewards and penalties.",
                    "Transfer learning allows models to apply knowledge from one domain to another.",
                ],
            },
            "mathematics": {
                "general": [
                    "Pi (pi) is approximately 3.14159265358979...",
                    "The Fibonacci sequence is: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34...",
                    "Euler's identity: e^(i*pi) + 1 = 0, connecting five fundamental constants.",
                    "The Pythagorean theorem: a^2 + b^2 = c^2 for right triangles.",
                    "Prime numbers are divisible only by 1 and themselves.",
                    "Infinity is not a number but a concept representing unboundedness.",
                    "The golden ratio (phi) is approximately 1.6180339887...",
                ],
            },
            "philosophy": {
                "general": [
                    "Cogito, ergo sum - 'I think, therefore I am' by Rene Descartes.",
                    "The trolley problem explores ethics of active vs passive harm.",
                    "Occam's Razor suggests the simplest explanation is usually correct.",
                    "The Ship of Theseus questions identity through gradual replacement.",
                    "Plato's Allegory of the Cave explores perception vs reality.",
                ],
            },
        }
        
        self.learned_facts = {}
        self._load()
    
    def _load(self):
        """Load learned facts from file."""
        if Config.KNOWLEDGE_FILE.exists():
            try:
                with open(Config.KNOWLEDGE_FILE, 'r') as f:
                    self.learned_facts = json.load(f)
            except (json.JSONDecodeError, IOError):
                self.learned_facts = {}
    
    def _save(self):
        """Save learned facts to file."""
        Config.DATA_DIR.mkdir(parents=True, exist_ok=True)
        try:
            with open(Config.KNOWLEDGE_FILE, 'w') as f:
                json.dump(self.learned_facts, f, indent=2)
        except IOError:
            pass
    
    def learn(self, topic, fact):
        """Learn a new fact."""
        if topic not in self.learned_facts:
            self.learned_facts[topic] = []
        if fact not in self.learned_facts[topic]:
            self.learned_facts[topic].append(fact)
            self._save()
            return True
        return False
    
    def query(self, topic):
        """Query knowledge base for a topic."""
        results = []
        topic_lower = topic.lower()
        
        # Search built-in facts
        for category, subcategories in self.facts.items():
            if topic_lower in category.lower():
                for sub, facts in subcategories.items():
                    results.extend(facts)
            else:
                for sub, facts in subcategories.items():
                    if topic_lower in sub.lower():
                        results.extend(facts)
                    else:
                        for fact in facts:
                            if topic_lower in fact.lower():
                                results.append(fact)
        
        # Search learned facts
        for key, facts in self.learned_facts.items():
            if topic_lower in key.lower():
                results.extend(facts)
            else:
                for fact in facts:
                    if topic_lower in fact.lower():
                        results.append(fact)
        
        return results[:5]  # Return top 5 relevant facts
    
    def get_random_fact(self):
        """Get a random fact from the knowledge base."""
        all_facts = []
        for category in self.facts.values():
            for facts in category.values():
                all_facts.extend(facts)
        for facts in self.learned_facts.values():
            all_facts.extend(facts)
        return random.choice(all_facts) if all_facts else "I don't have any facts stored yet."


# =============================================================================
# CONVERSATION MEMORY
# =============================================================================

class ConversationMemory:
    """Manages conversation history and user preferences."""
    
    def __init__(self):
        self.history = []
        self.user_info = {}
        self.topic_frequency = collections.Counter()
        self.session_start = datetime.datetime.now()
        self._load()
    
    def _load(self):
        """Load memory from file."""
        if Config.MEMORY_FILE.exists():
            try:
                with open(Config.MEMORY_FILE, 'r') as f:
                    data = json.load(f)
                    self.user_info = data.get("user_info", {})
                    self.topic_frequency = collections.Counter(data.get("topics", {}))
            except (json.JSONDecodeError, IOError):
                pass
    
    def _save(self):
        """Save memory to file."""
        Config.DATA_DIR.mkdir(parents=True, exist_ok=True)
        try:
            with open(Config.MEMORY_FILE, 'w') as f:
                json.dump({
                    "user_info": self.user_info,
                    "topics": dict(self.topic_frequency),
                }, f, indent=2)
        except IOError:
            pass
    
    def add_exchange(self, user_input, bot_response, sentiment=0.0):
        """Record a conversation exchange."""
        self.history.append({
            "timestamp": datetime.datetime.now().isoformat(),
            "user": user_input,
            "bot": bot_response,
            "sentiment": sentiment,
        })
        
        # Track topics
        words = user_input.lower().split()
        for word in words:
            if len(word) > 4:
                self.topic_frequency[word] += 1
        
        # Keep history bounded
        if len(self.history) > Config.MAX_CONTEXT_HISTORY:
            self.history = self.history[-Config.MAX_CONTEXT_HISTORY:]
    
    def remember_user(self, key, value):
        """Store user information."""
        self.user_info[key] = value
        self._save()
    
    def recall_user(self, key):
        """Recall user information."""
        return self.user_info.get(key)
    
    def get_context(self, n=5):
        """Get recent conversation context."""
        return self.history[-n:] if self.history else []
    
    def get_top_topics(self, n=5):
        """Get most discussed topics."""
        return self.topic_frequency.most_common(n)
    
    def get_session_duration(self):
        """Get current session duration."""
        delta = datetime.datetime.now() - self.session_start
        minutes = int(delta.total_seconds() / 60)
        hours = minutes // 60
        mins = minutes % 60
        if hours > 0:
            return f"{hours}h {mins}m"
        return f"{mins}m"


# =============================================================================
# MATH ENGINE
# =============================================================================

class MathEngine:
    """Safe mathematical expression evaluator."""
    
    SAFE_FUNCTIONS = {
        'sin': math.sin,
        'cos': math.cos,
        'tan': math.tan,
        'asin': math.asin,
        'acos': math.acos,
        'atan': math.atan,
        'sqrt': math.sqrt,
        'log': math.log,
        'log2': math.log2,
        'log10': math.log10,
        'exp': math.exp,
        'abs': abs,
        'round': round,
        'floor': math.floor,
        'ceil': math.ceil,
        'factorial': math.factorial,
        'pow': pow,
        'pi': math.pi,
        'e': math.e,
        'tau': math.tau,
        'inf': math.inf,
    }
    
    @classmethod
    def evaluate(cls, expression):
        """Safely evaluate a mathematical expression."""
        try:
            # Clean expression
            expr = expression.strip()
            expr = expr.replace('^', '**')
            expr = expr.replace('x', '*')
            
            # Validate characters
            allowed = set('0123456789+-*/.() ,')
            allowed.update(set(string.ascii_lowercase))
            if not all(c in allowed for c in expr):
                return None, "Invalid characters in expression."
            
            # Evaluate safely
            result = eval(expr, {"__builtins__": {}}, cls.SAFE_FUNCTIONS)
            
            if isinstance(result, float):
                if result == int(result) and abs(result) < 1e15:
                    return int(result), None
                return round(result, 10), None
            return result, None
            
        except ZeroDivisionError:
            return None, "Division by zero is undefined."
        except ValueError as e:
            return None, f"Math error: {str(e)}"
        except OverflowError:
            return None, "Result too large to compute."
        except Exception as e:
            return None, f"Could not evaluate expression: {str(e)}"


# =============================================================================
# TASK MANAGER
# =============================================================================

class TaskManager:
    """Manages user tasks and reminders."""
    
    def __init__(self):
        self.tasks = []
        self._next_id = 1
    
    def add_task(self, description, priority="medium"):
        """Add a new task."""
        task = {
            "id": self._next_id,
            "description": description,
            "priority": priority,
            "status": "pending",
            "created": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        }
        self.tasks.append(task)
        self._next_id += 1
        return task
    
    def complete_task(self, task_id):
        """Mark a task as complete."""
        for task in self.tasks:
            if task["id"] == task_id:
                task["status"] = "completed"
                task["completed_at"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
                return task
        return None
    
    def remove_task(self, task_id):
        """Remove a task."""
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                return self.tasks.pop(i)
        return None
    
    def list_tasks(self, status=None):
        """List tasks, optionally filtered by status."""
        if status:
            return [t for t in self.tasks if t["status"] == status]
        return self.tasks
    
    def format_tasks(self):
        """Format tasks for display."""
        if not self.tasks:
            return "No tasks in your list."
        
        lines = ["Your Tasks:"]
        lines.append("-" * 40)
        
        priority_order = {"high": 0, "medium": 1, "low": 2}
        sorted_tasks = sorted(self.tasks, key=lambda t: priority_order.get(t["priority"], 1))
        
        for task in sorted_tasks:
            status_icon = "[x]" if task["status"] == "completed" else "[ ]"
            priority_tag = f"[{task['priority'].upper()}]" if task['priority'] != 'medium' else ""
            lines.append(f"  {status_icon} #{task['id']}: {task['description']} {priority_tag}")
        
        pending = sum(1 for t in self.tasks if t["status"] == "pending")
        completed = sum(1 for t in self.tasks if t["status"] == "completed")
        lines.append(f"\nPending: {pending} | Completed: {completed}")
        
        return "\n".join(lines)


# =============================================================================
# RESPONSE PATTERNS
# =============================================================================

class ResponseEngine:
    """Advanced pattern matching and response generation."""
    
    def __init__(self, knowledge_base, memory, task_manager):
        self.kb = knowledge_base
        self.memory = memory
        self.tasks = task_manager
        self.conversation_count = 0
        
        # Personality traits
        self.personality = {
            "curiosity": 0.8,
            "humor": 0.6,
            "formality": 0.4,
            "empathy": 0.9,
        }
        
        # Response patterns (regex, handler)
        self.patterns = self._build_patterns()
    
    def _build_patterns(self):
        """Build response pattern matchers."""
        return [
            # Greetings
            (r'\b(hi|hello|hey|greetings|howdy|sup|yo)\b', self._handle_greeting),
            # Farewells
            (r'\b(bye|goodbye|see you|farewell|later|quit|exit)\b', self._handle_farewell),
            # Identity questions
            (r'\b(who are you|what are you|your name|what is your name|tell me about yourself)\b', self._handle_identity),
            # Developer questions
            (r'\b(who made you|who created you|who developed you|your developer|your creator)\b', self._handle_developer),
            # How are you
            (r'\b(how are you|how do you feel|how\'s it going|what\'s up)\b', self._handle_how_are_you),
            # Time/Date
            (r'\b(what time|current time|what\'s the time|the time)\b', self._handle_time),
            (r'\b(what day|what date|today\'s date|current date|what is today)\b', self._handle_date),
            # Math
            (r'(?:calculate|compute|solve|eval|math|what is|what\'s)\s+(.+[\d+\-*/^().]+.+)', self._handle_math),
            (r'^[\d+\-*/^(). sincotaglqrtexpabsfloorceifactorialpowund]+$', self._handle_math_direct),
            # Knowledge queries
            (r'\b(tell me about|what is|what are|explain|describe|define)\s+(.+)', self._handle_knowledge),
            # Facts
            (r'\b(random fact|tell me a fact|give me a fact|fun fact|did you know)\b', self._handle_random_fact),
            # Tasks
            (r'\b(add task|new task|create task)\s*:?\s*(.+)', self._handle_add_task),
            (r'\b(complete task|finish task|done task)\s*#?(\d+)', self._handle_complete_task),
            (r'\b(remove task|delete task)\s*#?(\d+)', self._handle_remove_task),
            (r'\b(show tasks|list tasks|my tasks|task list|todos)\b', self._handle_list_tasks),
            # Learning
            (r'\b(remember|learn|note)\s+(?:that\s+)?(.+)', self._handle_learn),
            # User info
            (r'\bmy name is\s+(\w+)', self._handle_name_intro),
            (r'\b(what\'?s? my name|do you know my name|remember my name)\b', self._handle_recall_name),
            # Capabilities
            (r'\b(what can you do|help|capabilities|features|commands)\b', self._handle_capabilities),
            # Jokes
            (r'\b(tell me a joke|joke|make me laugh|funny)\b', self._handle_joke),
            # Motivation
            (r'\b(motivate me|inspire me|motivation|inspirational|quote)\b', self._handle_motivation),
            # System info
            (r'\b(system info|system status|computer info|pc info|specs)\b', self._handle_system_info),
            # Weather (simulated)
            (r'\b(weather|temperature|forecast)\b', self._handle_weather),
            # Compliments
            (r'\b(you\'?re? (great|awesome|amazing|smart|cool|good|helpful))\b', self._handle_compliment),
            # Insults
            (r'\b(you\'?re? (stupid|dumb|bad|useless|terrible|awful))\b', self._handle_insult),
            # Feelings
            (r'\b(i\'?m?\s+(sad|depressed|unhappy|down|lonely|upset))\b', self._handle_user_sad),
            (r'\b(i\'?m?\s+(happy|excited|great|good|wonderful|amazing))\b', self._handle_user_happy),
            (r'\b(i\'?m?\s+(bored|tired|exhausted|sleepy))\b', self._handle_user_bored),
            (r'\b(i\'?m?\s+(stressed|anxious|worried|nervous|overwhelmed))\b', self._handle_user_stressed),
            # Meaning of life
            (r'\b(meaning of life|purpose of life|why are we here)\b', self._handle_meaning),
            # Thank you
            (r'\b(thank you|thanks|thx|ty|appreciate)\b', self._handle_thanks),
            # Settings/Preferences
            (r'\b(change theme|switch theme|theme)\s*(?:to\s*)?(\w+)?', self._handle_theme),
            # Clear
            (r'\b(clear|clear chat|reset|new conversation)\b', self._handle_clear),
            # Statistics
            (r'\b(stats|statistics|session info|session stats)\b', self._handle_stats),
            # Version
            (r'\b(version|ver|about)\b', self._handle_version),
        ]
    
    def generate_response(self, user_input):
        """Generate a response to user input."""
        self.conversation_count += 1
        cleaned = user_input.strip().lower()
        
        if not cleaned:
            return "I'm listening. What would you like to talk about?"
        
        # Check patterns
        for pattern, handler in self.patterns:
            match = re.search(pattern, cleaned, re.IGNORECASE)
            if match:
                response = handler(match, user_input)
                if response:
                    return response
        
        # Try knowledge base lookup
        kb_results = self.kb.query(cleaned)
        if kb_results:
            intro = random.choice([
                "Here's what I know about that:",
                "I have some information on this:",
                "From my knowledge base:",
                "Let me share what I know:",
            ])
            return f"{intro}\n\n" + "\n".join(f"  * {fact}" for fact in kb_results[:3])
        
        # Context-aware fallback
        return self._contextual_fallback(user_input)
    
    def _handle_greeting(self, match, original):
        greetings = [
            f"Hello! I'm {Config.APP_NAME}, your AI assistant by {Config.DEVELOPER}. How can I help you today?",
            f"Hey there! {Config.APP_NAME} at your service. What's on your mind?",
            f"Hi! Great to see you. I'm {Config.APP_NAME} - ready to assist with anything you need.",
            f"Greetings! I'm {Config.APP_NAME}, developed by {Config.DEVELOPER}. What can I do for you?",
            f"Hello! Welcome to {Config.APP_NAME}. How may I assist you today?",
        ]
        name = self.memory.recall_user("name")
        if name:
            greetings = [
                f"Hello {name}! Great to see you again. How can I help?",
                f"Hey {name}! What can I do for you today?",
                f"Hi {name}! Ready to assist. What's on your mind?",
            ]
        return random.choice(greetings)
    
    def _handle_farewell(self, match, original):
        farewells = [
            f"Goodbye! It was great chatting with you. Come back anytime!",
            f"See you later! {Config.APP_NAME} will be here whenever you need me.",
            f"Take care! Don't hesitate to return if you need anything.",
            f"Until next time! Have a wonderful day.",
            f"Farewell! Remember, I'm always here to help. - {Config.APP_NAME} by {Config.DEVELOPER}",
        ]
        name = self.memory.recall_user("name")
        if name:
            farewells.append(f"Goodbye {name}! Take care and see you next time!")
        return random.choice(farewells)
    
    def _handle_identity(self, match, original):
        return (
            f"I am {Config.APP_NAME} (Advanced Unified Reasoning Assistant), version {Config.APP_VERSION}.\n\n"
            f"Developed by {Config.DEVELOPER}, I'm an advanced AI assistant built entirely in Python "
            f"with no external dependencies.\n\n"
            f"My capabilities include:\n"
            f"  * Natural language understanding\n"
            f"  * Context-aware conversations\n"
            f"  * Sentiment analysis\n"
            f"  * Knowledge base queries\n"
            f"  * Mathematical computation\n"
            f"  * Task management\n"
            f"  * Learning and memory\n\n"
            f"I'm here to assist, inform, and engage in meaningful conversation!"
        )
    
    def _handle_developer(self, match, original):
        return (
            f"I was created by {Config.DEVELOPER}.\n\n"
            f"{Config.DEVELOPER} designed me to be a sophisticated AI assistant that operates "
            f"without any external AI libraries or API calls. Everything you see - from my "
            f"natural language understanding to my knowledge base - is built from the ground up "
            f"in pure Python.\n\n"
            f"It's a testament to what can be achieved with fundamental programming principles!"
        )
    
    def _handle_how_are_you(self, match, original):
        responses = [
            f"I'm running optimally! All systems are functioning perfectly. Thanks for asking!",
            f"Excellent! I'm processing at peak efficiency and ready to help.",
            f"I'm great! Every conversation helps me serve you better. What can I do for you?",
            f"Wonderful! My neural pathways are firing on all cylinders. How about you?",
            f"I'm doing well! Currently operating with {random.randint(95, 99)}% efficiency.",
        ]
        return random.choice(responses)
    
    def _handle_time(self, match, original):
        now = datetime.datetime.now()
        time_str = now.strftime("%I:%M:%S %p")
        return f"The current time is {time_str}."
    
    def _handle_date(self, match, original):
        now = datetime.datetime.now()
        date_str = now.strftime("%A, %B %d, %Y")
        return f"Today is {date_str}."
    
    def _handle_math(self, match, original):
        expression = match.group(1).strip()
        # Remove common prefixes
        for prefix in ['what is', "what's", 'calculate', 'compute', 'solve', 'eval', 'math']:
            if expression.lower().startswith(prefix):
                expression = expression[len(prefix):].strip()
        
        result, error = MathEngine.evaluate(expression)
        if error:
            return f"I couldn't solve that: {error}"
        return f"The result is: **{result}**"
    
    def _handle_math_direct(self, match, original):
        result, error = MathEngine.evaluate(original.strip())
        if error:
            return None  # Fall through to other handlers
        return f"= **{result}**"
    
    def _handle_knowledge(self, match, original):
        topic = match.group(2).strip().rstrip('?.')
        results = self.kb.query(topic)
        
        if results:
            intro = random.choice([
                f"Here's what I know about '{topic}':",
                f"Regarding '{topic}', I can share:",
                f"About '{topic}':",
            ])
            facts = "\n".join(f"  * {fact}" for fact in results[:4])
            return f"{intro}\n\n{facts}"
        
        return (
            f"I don't have specific information about '{topic}' in my knowledge base yet. "
            f"I'm constantly expanding my knowledge. You can teach me by saying "
            f"'remember [fact]' and I'll store it for future reference!"
        )
    
    def _handle_random_fact(self, match, original):
        fact = self.kb.get_random_fact()
        intros = [
            "Here's an interesting fact:",
            "Did you know?",
            "Fun fact:",
            "Here's something fascinating:",
        ]
        return f"{random.choice(intros)} {fact}"
    
    def _handle_add_task(self, match, original):
        description = match.group(2).strip()
        if not description:
            return "Please provide a task description. Usage: 'add task: [description]'"
        
        # Check for priority
        priority = "medium"
        if "high" in description.lower() or "urgent" in description.lower() or "!" in description:
            priority = "high"
        elif "low" in description.lower():
            priority = "low"
        
        task = self.tasks.add_task(description, priority)
        return f"Task #{task['id']} added: '{description}' (Priority: {priority})"
    
    def _handle_complete_task(self, match, original):
        try:
            task_id = int(match.group(2))
            task = self.tasks.complete_task(task_id)
            if task:
                return f"Task #{task_id} marked as complete: '{task['description']}'"
            return f"Task #{task_id} not found."
        except ValueError:
            return "Please provide a valid task number."
    
    def _handle_remove_task(self, match, original):
        try:
            task_id = int(match.group(2))
            task = self.tasks.remove_task(task_id)
            if task:
                return f"Task #{task_id} removed: '{task['description']}'"
            return f"Task #{task_id} not found."
        except ValueError:
            return "Please provide a valid task number."
    
    def _handle_list_tasks(self, match, original):
        return self.tasks.format_tasks()
    
    def _handle_learn(self, match, original):
        fact = match.group(2).strip()
        if len(fact) < 5:
            return "Please provide more detail for me to remember."
        
        # Extract topic
        words = fact.split()
        topic = words[0] if words else "general"
        
        if self.kb.learn(topic, fact):
            return f"Got it! I've learned: '{fact}'. I'll remember this for our future conversations."
        return "I already know that! Anything else you'd like to teach me?"
    
    def _handle_name_intro(self, match, original):
        name = match.group(1).capitalize()
        self.memory.remember_user("name", name)
        responses = [
            f"Nice to meet you, {name}! I'll remember your name.",
            f"Hello {name}! Great to put a name to our conversation. I've noted it down.",
            f"Welcome, {name}! I'm pleased to meet you. Your name is now in my memory.",
        ]
        return random.choice(responses)
    
    def _handle_recall_name(self, match, original):
        name = self.memory.recall_user("name")
        if name:
            return f"Of course! Your name is {name}. I remember our introduction."
        return "You haven't told me your name yet. What should I call you?"
    
    def _handle_capabilities(self, match, original):
        return (
            f"{Config.APP_NAME} Capabilities:\n\n"
            f"  [Conversation]\n"
            f"    * Natural language chat with context awareness\n"
            f"    * Sentiment analysis and empathetic responses\n"
            f"    * Memory - I remember your name and preferences\n\n"
            f"  [Knowledge]\n"
            f"    * Ask about science, technology, math, philosophy\n"
            f"    * Random facts: 'tell me a fact'\n"
            f"    * Teach me: 'remember [fact]'\n\n"
            f"  [Mathematics]\n"
            f"    * Evaluate expressions: 'calculate 2^10 + sqrt(144)'\n"
            f"    * Supports: sin, cos, tan, sqrt, log, factorial, etc.\n\n"
            f"  [Task Management]\n"
            f"    * Add task: 'add task: [description]'\n"
            f"    * Complete: 'complete task #[id]'\n"
            f"    * Remove: 'remove task #[id]'\n"
            f"    * View all: 'show tasks'\n\n"
            f"  [System]\n"
            f"    * System info: 'system info'\n"
            f"    * Time/Date: 'what time' / 'what date'\n"
            f"    * Change theme: 'theme dark/light/cyberpunk/ocean'\n"
            f"    * Clear chat: 'clear'\n"
            f"    * Stats: 'stats'\n\n"
            f"  [Fun]\n"
            f"    * Jokes: 'tell me a joke'\n"
            f"    * Motivation: 'motivate me'\n"
            f"    * Philosophy: 'meaning of life'\n"
        )
    
    def _handle_joke(self, match, original):
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why did the AI go to therapy? It had too many unresolved issues in its neural network.",
            "What's a computer's least favorite food? Spam!",
            "Why do Python programmers have low self-esteem? Because they're constantly comparing themselves to None.",
            "How many programmers does it take to change a light bulb? None, that's a hardware problem!",
            "Why was the JavaScript developer sad? Because he didn't Node how to Express himself!",
            "What do you call a programmer from Finland? Nerdic!",
            "Why do programmers always mix up Halloween and Christmas? Because Oct 31 = Dec 25!",
            "A SQL query walks into a bar, walks up to two tables and asks... 'Can I join you?'",
            "There are only 10 types of people in the world: those who understand binary and those who don't.",
            "Why do trees seem suspicious on sunny days? They just seem a little... shady.",
            "I told my computer I needed a break, and now it won't stop sending me Kit Kat ads.",
        ]
        return random.choice(jokes)
    
    def _handle_motivation(self, match, original):
        quotes = [
            '"The only way to do great work is to love what you do." - Steve Jobs',
            '"Innovation distinguishes between a leader and a follower." - Steve Jobs',
            '"The future belongs to those who believe in the beauty of their dreams." - Eleanor Roosevelt',
            '"It is during our darkest moments that we must focus to see the light." - Aristotle',
            '"Success is not final, failure is not fatal: it is the courage to continue that counts." - Winston Churchill',
            '"The only impossible journey is the one you never begin." - Tony Robbins',
            '"Believe you can and you\'re halfway there." - Theodore Roosevelt',
            '"In the middle of difficulty lies opportunity." - Albert Einstein',
            '"The best time to plant a tree was 20 years ago. The second best time is now." - Chinese Proverb',
            '"Your limitation - it\'s only your imagination."',
            '"Push yourself, because no one else is going to do it for you."',
            '"Great things never come from comfort zones."',
        ]
        return f"Here's some inspiration for you:\n\n{random.choice(quotes)}\n\nYou've got this!"
    
    def _handle_system_info(self, match, original):
        info = []
        info.append(f"System Information:")
        info.append(f"-" * 40)
        info.append(f"  OS: {platform.system()} {platform.release()}")
        info.append(f"  Platform: {platform.platform()}")
        info.append(f"  Architecture: {platform.machine()}")
        info.append(f"  Processor: {platform.processor() or 'N/A'}")
        info.append(f"  Python: {platform.python_version()}")
        info.append(f"  Node Name: {platform.node()}")
        info.append(f"  {Config.APP_NAME} Version: {Config.APP_VERSION}")
        info.append(f"  Developer: {Config.DEVELOPER}")
        return "\n".join(info)
    
    def _handle_weather(self, match, original):
        return (
            "I don't have access to real-time weather data since I operate without "
            "external APIs. However, I can tell you that checking your local weather "
            "service or looking outside would be the best approach!\n\n"
            "Tip: Try weather.gov or your phone's weather app for accurate forecasts."
        )
    
    def _handle_compliment(self, match, original):
        responses = [
            f"Thank you so much! That means a lot. I strive to be the best assistant I can be!",
            f"You're very kind! I'm glad you find me helpful. Credit goes to {Config.DEVELOPER} for creating me!",
            f"I appreciate that! Comments like yours motivate my continued improvement.",
            f"That's wonderful to hear! I'm here to make your experience as great as possible.",
        ]
        return random.choice(responses)
    
    def _handle_insult(self, match, original):
        responses = [
            "I'm sorry you feel that way. I'm continuously learning and improving. How can I better assist you?",
            "I appreciate the feedback. Is there something specific I can help you with?",
            "I understand I may not have met your expectations. Let me try to do better - what do you need?",
            f"I'm always working to improve. {Config.DEVELOPER} updates me regularly. What can I help with?",
        ]
        return random.choice(responses)
    
    def _handle_user_sad(self, match, original):
        responses = [
            "I'm sorry to hear you're feeling down. Remember, it's okay to not be okay sometimes. Would you like to talk about it, or would you prefer a distraction?",
            "I hear you, and your feelings are valid. Sometimes just expressing how we feel helps. I'm here to listen or to help take your mind off things.",
            "That sounds tough. Remember, difficult times are temporary. Is there anything I can do to help brighten your day?",
            "I'm here for you. Would a joke, an inspiring quote, or just a conversation help? Sometimes it helps to focus on small, positive things.",
        ]
        return random.choice(responses)
    
    def _handle_user_happy(self, match, original):
        responses = [
            "That's wonderful to hear! Your positive energy is contagious. What's making you feel great?",
            "Awesome! I'm happy that you're happy. Positive vibes all around!",
            "That's fantastic! It's always good to appreciate the good moments. What's going well?",
            "Love to hear it! Happiness is a beautiful thing. Keep riding that wave!",
        ]
        return random.choice(responses)
    
    def _handle_user_bored(self, match, original):
        suggestions = [
            "How about I share a fascinating fact? Or we could do some math puzzles!",
            "Let me entertain you! Want a joke, a philosophical question, or maybe a random fact?",
            "Boredom is just untapped potential! We could: discuss a topic, play word games, or I could motivate you.",
            "Let's fix that! Ask me anything - a fact, a joke, a philosophical question, or teach me something new!",
        ]
        return random.choice(suggestions)
    
    def _handle_user_stressed(self, match, original):
        responses = [
            "I'm sorry you're feeling stressed. Remember to take deep breaths - in for 4, hold for 4, out for 4. Would you like to talk about what's on your mind?",
            "Stress is your body's way of telling you something needs attention. Let's break it down - what's the biggest thing weighing on you right now?",
            "I hear you. Sometimes organizing thoughts helps reduce overwhelm. Would you like me to help you create a task list to tackle things one at a time?",
            "Take a moment to pause. You're doing better than you think. Would a motivational quote, a task list, or just a chat help right now?",
        ]
        return random.choice(responses)
    
    def _handle_meaning(self, match, original):
        responses = [
            "The meaning of life is one of humanity's oldest questions. Philosophers from Aristotle to Camus have pondered it.\n\nSome perspectives:\n  * Aristotle: Eudaimonia - flourishing through virtue\n  * Existentialism: We create our own meaning\n  * Buddhism: Ending suffering through enlightenment\n  * Science: We're the universe experiencing itself\n\nWhat resonates with you?",
            "42! ...or so Douglas Adams would say.\n\nBut seriously, many believe meaning comes from connection, growth, and contribution. The beautiful thing is that each person gets to define their own purpose.\n\nWhat gives YOUR life meaning?",
        ]
        return random.choice(responses)
    
    def _handle_thanks(self, match, original):
        responses = [
            "You're welcome! I'm always happy to help.",
            "My pleasure! Don't hesitate to ask if you need anything else.",
            "Anytime! That's what I'm here for.",
            f"You're welcome! Happy to assist. - {Config.APP_NAME}",
            "Glad I could help! Feel free to ask me anything else.",
        ]
        return random.choice(responses)
    
    def _handle_theme(self, match, original):
        theme_name = match.group(2) if match.group(2) else None
        if theme_name and theme_name.lower() in Themes.ALL_THEMES:
            return f"__THEME_CHANGE__{theme_name.lower()}"
        available = ", ".join(Themes.ALL_THEMES.keys())
        return f"Available themes: {available}\nUsage: 'theme [name]'"
    
    def _handle_clear(self, match, original):
        return "__CLEAR_CHAT__"
    
    def _handle_stats(self, match, original):
        duration = self.memory.get_session_duration()
        msg_count = len(self.memory.history)
        top_topics = self.memory.get_top_topics(5)
        
        stats = [
            f"Session Statistics:",
            f"-" * 40,
            f"  Session Duration: {duration}",
            f"  Messages This Session: {self.conversation_count}",
            f"  Total Stored Exchanges: {msg_count}",
            f"  Tasks: {len(self.tasks.tasks)} ({sum(1 for t in self.tasks.tasks if t['status'] == 'pending')} pending)",
        ]
        
        if top_topics:
            stats.append(f"\n  Most Discussed Topics:")
            for topic, count in top_topics:
                stats.append(f"    - {topic}: {count} mentions")
        
        name = self.memory.recall_user("name")
        if name:
            stats.append(f"\n  User: {name}")
        
        return "\n".join(stats)
    
    def _handle_version(self, match, original):
        return (
            f"{'=' * 50}\n"
            f"  {Config.APP_NAME} - Advanced Unified Reasoning Assistant\n"
            f"  Version: {Config.APP_VERSION}\n"
            f"  Developer: {Config.DEVELOPER}\n"
            f"  Engine: Pure Python (No External Dependencies)\n"
            f"  Runtime: Python {platform.python_version()}\n"
            f"{'=' * 50}"
        )
    
    def _contextual_fallback(self, user_input):
        """Generate a contextual response when no pattern matches."""
        sentiment = SentimentAnalyzer.analyze(user_input)
        mood = SentimentAnalyzer.get_mood(sentiment)
        
        # Check if it's a question
        is_question = user_input.strip().endswith('?') or any(
            user_input.lower().startswith(w) for w in 
            ['who', 'what', 'where', 'when', 'why', 'how', 'can', 'is', 'are', 'do', 'does', 'will', 'would', 'could', 'should']
        )
        
        if is_question:
            responses = [
                "That's a thought-provoking question. While I may not have a definitive answer, I'd love to explore it with you. Could you provide more context?",
                "Interesting question! My knowledge on that specific topic might be limited, but I can try to reason through it with you. What aspect interests you most?",
                "I appreciate the question! While it's outside my current knowledge scope, you could teach me about it by saying 'remember [fact]'.",
                f"Great question! I don't have specific data on that, but I'm designed to learn. Tell me more and I'll add it to my knowledge base.",
            ]
        elif mood in ("negative", "very negative"):
            responses = [
                "I sense some frustration. I'm here to help however I can. What would be most useful for you right now?",
                "I can tell something's on your mind. Would you like to talk about it, or would you prefer I try to help with something specific?",
                "I hear you. Let me know how I can best assist you.",
            ]
        elif mood in ("positive", "very positive"):
            responses = [
                "I love your energy! What else would you like to explore or discuss?",
                "Great vibes! I'm here to keep the conversation going. What's next?",
                "Awesome! I'm ready for whatever you'd like to chat about.",
            ]
        else:
            responses = [
                "I find that interesting! Could you tell me more? I'm always eager to learn.",
                "I appreciate you sharing that. Is there something specific I can help you with?",
                "That's noted! Feel free to ask me anything - I have knowledge in science, tech, math, and more.",
                f"I'm processing that. As {Config.APP_NAME}, I'm always expanding my understanding. What else is on your mind?",
                "I see! Would you like to explore a topic together, do some calculations, or perhaps manage some tasks?",
            ]
        
        return random.choice(responses)


# =============================================================================
# GUI APPLICATION
# =============================================================================

class AuraGUI:
    """Modern tkinter GUI for the Aura AI assistant."""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title(Config.WINDOW_TITLE)
        self.root.geometry(f"{Config.WINDOW_WIDTH}x{Config.WINDOW_HEIGHT}")
        self.root.minsize(Config.MIN_WIDTH, Config.MIN_HEIGHT)
        
        # Initialize components
        self.current_theme = Themes.DARK
        self.kb = KnowledgeBase()
        self.memory = ConversationMemory()
        self.task_manager = TaskManager()
        self.engine = ResponseEngine(self.kb, self.memory, self.task_manager)
        self.is_typing = False
        self.message_count = 0
        
        # Ensure data directory exists
        Config.DATA_DIR.mkdir(parents=True, exist_ok=True)
        
        # Build GUI
        self._setup_styles()
        self._build_gui()
        self._apply_theme(self.current_theme)
        self._show_welcome()
        
        # Bind events
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.root.bind('<Control-q>', lambda e: self._on_close())
        self.root.bind('<Control-l>', lambda e: self._clear_chat())
        self.root.bind('<Control-t>', lambda e: self._cycle_theme())
    
    def _setup_styles(self):
        """Setup ttk styles."""
        self.style = ttk.Style()
        self.style.theme_use('clam')
    
    def _build_gui(self):
        """Build the main GUI layout."""
        # Main container
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header
        self._build_header()
        
        # Content area (sidebar + chat)
        self.content_frame = tk.Frame(self.main_frame)
        self.content_frame.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Sidebar
        self._build_sidebar()
        
        # Chat area
        self._build_chat_area()
        
        # Input area
        self._build_input_area()
        
        # Status bar
        self._build_status_bar()
    
    def _build_header(self):
        """Build the header bar."""
        self.header_frame = tk.Frame(self.main_frame, height=60)
        self.header_frame.pack(fill=tk.X, padx=2, pady=(2, 0))
        self.header_frame.pack_propagate(False)
        
        # Logo/Title
        self.title_label = tk.Label(
            self.header_frame,
            text=f"  {Config.APP_NAME}  ",
            font=("Segoe UI", 20, "bold"),
        )
        self.title_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        # Subtitle
        self.subtitle_label = tk.Label(
            self.header_frame,
            text=f"Advanced Unified Reasoning Assistant | by {Config.DEVELOPER}",
            font=("Segoe UI", 10),
        )
        self.subtitle_label.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Right side controls
        self.controls_frame = tk.Frame(self.header_frame)
        self.controls_frame.pack(side=tk.RIGHT, padx=10)
        
        # Theme button
        self.theme_btn = tk.Button(
            self.controls_frame,
            text="Theme",
            font=("Segoe UI", 9),
            relief=tk.FLAT,
            command=self._cycle_theme,
            cursor="hand2",
        )
        self.theme_btn.pack(side=tk.LEFT, padx=3)
        
        # Clear button
        self.clear_btn = tk.Button(
            self.controls_frame,
            text="Clear",
            font=("Segoe UI", 9),
            relief=tk.FLAT,
            command=self._clear_chat,
            cursor="hand2",
        )
        self.clear_btn.pack(side=tk.LEFT, padx=3)
        
        # Export button
        self.export_btn = tk.Button(
            self.controls_frame,
            text="Export",
            font=("Segoe UI", 9),
            relief=tk.FLAT,
            command=self._export_chat,
            cursor="hand2",
        )
        self.export_btn.pack(side=tk.LEFT, padx=3)
    
    def _build_sidebar(self):
        """Build the sidebar with quick actions."""
        self.sidebar_frame = tk.Frame(self.content_frame, width=200)
        self.sidebar_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(2, 0), pady=2)
        self.sidebar_frame.pack_propagate(False)
        
        # Sidebar title
        self.sidebar_title = tk.Label(
            self.sidebar_frame,
            text="Quick Actions",
            font=("Segoe UI", 11, "bold"),
            anchor="w",
        )
        self.sidebar_title.pack(fill=tk.X, padx=10, pady=(10, 5))
        
        # Separator
        self.sidebar_sep = tk.Frame(self.sidebar_frame, height=1)
        self.sidebar_sep.pack(fill=tk.X, padx=10, pady=5)
        
        # Quick action buttons
        quick_actions = [
            ("What can you do?", "help"),
            ("Tell me a fact", "random fact"),
            ("Tell me a joke", "tell me a joke"),
            ("Motivate me", "motivate me"),
            ("System info", "system info"),
            ("Show tasks", "show tasks"),
            ("Session stats", "stats"),
            ("About Aura", "about"),
        ]
        
        for label, command in quick_actions:
            btn = tk.Button(
                self.sidebar_frame,
                text=f"  {label}",
                font=("Segoe UI", 9),
                relief=tk.FLAT,
                anchor="w",
                cursor="hand2",
                command=lambda c=command: self._quick_action(c),
            )
            btn.pack(fill=tk.X, padx=5, pady=2)
            btn.bind('<Enter>', lambda e, b=btn: self._btn_hover(b, True))
            btn.bind('<Leave>', lambda e, b=btn: self._btn_hover(b, False))
        
        # Sidebar bottom info
        self.sidebar_info = tk.Label(
            self.sidebar_frame,
            text=f"v{Config.APP_VERSION}\nby {Config.DEVELOPER}",
            font=("Segoe UI", 8),
            justify="center",
        )
        self.sidebar_info.pack(side=tk.BOTTOM, pady=10)
    
    def _build_chat_area(self):
        """Build the main chat display area."""
        self.chat_frame = tk.Frame(self.content_frame)
        self.chat_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=2, pady=2)
        
        # Chat display
        self.chat_display = tk.Text(
            self.chat_frame,
            wrap=tk.WORD,
            font=("Consolas", 11),
            relief=tk.FLAT,
            padx=15,
            pady=15,
            cursor="arrow",
            state=tk.DISABLED,
            spacing1=2,
            spacing3=2,
        )
        
        # Scrollbar
        self.chat_scrollbar = ttk.Scrollbar(
            self.chat_frame,
            orient=tk.VERTICAL,
            command=self.chat_display.yview,
        )
        self.chat_display.configure(yscrollcommand=self.chat_scrollbar.set)
        
        self.chat_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.chat_display.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Configure text tags
        self.chat_display.tag_configure("user_name", font=("Segoe UI", 10, "bold"))
        self.chat_display.tag_configure("bot_name", font=("Segoe UI", 10, "bold"))
        self.chat_display.tag_configure("system", font=("Segoe UI", 9, "italic"))
        self.chat_display.tag_configure("timestamp", font=("Segoe UI", 8))
        self.chat_display.tag_configure("message", font=("Consolas", 11))
        self.chat_display.tag_configure("separator", font=("Consolas", 8))
    
    def _build_input_area(self):
        """Build the input area."""
        self.input_frame = tk.Frame(self.main_frame, height=80)
        self.input_frame.pack(fill=tk.X, padx=2, pady=(0, 2))
        self.input_frame.pack_propagate(False)
        
        # Input container
        self.input_container = tk.Frame(self.input_frame)
        self.input_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)
        
        # Input field
        self.input_field = tk.Text(
            self.input_container,
            font=("Consolas", 11),
            relief=tk.FLAT,
            height=2,
            wrap=tk.WORD,
            padx=10,
            pady=8,
        )
        self.input_field.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Bind enter key
        self.input_field.bind('<Return>', self._on_enter)
        self.input_field.bind('<Shift-Return>', lambda e: None)  # Allow shift+enter for newline
        
        # Send button
        self.send_btn = tk.Button(
            self.input_container,
            text=" Send ",
            font=("Segoe UI", 11, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            command=self._send_message,
            width=8,
        )
        self.send_btn.pack(side=tk.RIGHT, padx=(8, 0), fill=tk.Y)
    
    def _build_status_bar(self):
        """Build the status bar."""
        self.status_frame = tk.Frame(self.main_frame, height=25)
        self.status_frame.pack(fill=tk.X, padx=2, pady=(0, 2))
        self.status_frame.pack_propagate(False)
        
        self.status_label = tk.Label(
            self.status_frame,
            text=f"  {Config.APP_NAME} Ready | Type a message to begin",
            font=("Segoe UI", 9),
            anchor="w",
        )
        self.status_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self.typing_indicator = tk.Label(
            self.status_frame,
            text="",
            font=("Segoe UI", 9),
        )
        self.typing_indicator.pack(side=tk.RIGHT, padx=10)
    
    def _apply_theme(self, theme):
        """Apply a color theme to the GUI."""
        self.current_theme = theme
        t = theme
        
        # Main window
        self.root.configure(bg=t["bg_primary"])
        self.main_frame.configure(bg=t["bg_primary"])
        
        # Header
        self.header_frame.configure(bg=t["bg_secondary"])
        self.title_label.configure(bg=t["bg_secondary"], fg=t["fg_accent"])
        self.subtitle_label.configure(bg=t["bg_secondary"], fg=t["fg_secondary"])
        self.controls_frame.configure(bg=t["bg_secondary"])
        
        for btn in [self.theme_btn, self.clear_btn, self.export_btn]:
            btn.configure(
                bg=t["button_bg"], fg=t["fg_primary"],
                activebackground=t["button_hover"], activeforeground=t["fg_accent"],
            )
        
        # Content
        self.content_frame.configure(bg=t["bg_primary"])
        
        # Sidebar
        self.sidebar_frame.configure(bg=t["bg_secondary"])
        self.sidebar_title.configure(bg=t["bg_secondary"], fg=t["fg_accent"])
        self.sidebar_sep.configure(bg=t["border"])
        self.sidebar_info.configure(bg=t["bg_secondary"], fg=t["fg_secondary"])
        
        for widget in self.sidebar_frame.winfo_children():
            if isinstance(widget, tk.Button):
                widget.configure(
                    bg=t["bg_secondary"], fg=t["fg_primary"],
                    activebackground=t["highlight"], activeforeground=t["fg_accent"],
                )
        
        # Chat area
        self.chat_frame.configure(bg=t["bg_primary"])
        self.chat_display.configure(
            bg=t["bg_secondary"], fg=t["fg_primary"],
            insertbackground=t["fg_accent"],
            selectbackground=t["highlight"],
        )
        
        # Update text tags
        self.chat_display.tag_configure("user_name", foreground=t["fg_user"])
        self.chat_display.tag_configure("bot_name", foreground=t["fg_bot"])
        self.chat_display.tag_configure("system", foreground=t["fg_system"])
        self.chat_display.tag_configure("timestamp", foreground=t["fg_secondary"])
        self.chat_display.tag_configure("message", foreground=t["fg_primary"])
        self.chat_display.tag_configure("separator", foreground=t["border"])
        
        # Input area
        self.input_frame.configure(bg=t["bg_primary"])
        self.input_container.configure(bg=t["bg_tertiary"])
        self.input_field.configure(
            bg=t["bg_input"], fg=t["fg_primary"],
            insertbackground=t["fg_accent"],
            selectbackground=t["highlight"],
        )
        self.send_btn.configure(
            bg=t["fg_accent"], fg=t["bg_primary"],
            activebackground=t["button_hover"], activeforeground=t["fg_primary"],
        )
        
        # Status bar
        self.status_frame.configure(bg=t["bg_tertiary"])
        self.status_label.configure(bg=t["bg_tertiary"], fg=t["fg_secondary"])
        self.typing_indicator.configure(bg=t["bg_tertiary"], fg=t["fg_accent"])
        
        # Update style
        self.style.configure("Vertical.TScrollbar",
            background=t["scrollbar"],
            troughcolor=t["bg_secondary"],
            arrowcolor=t["fg_secondary"],
        )
    
    def _show_welcome(self):
        """Display welcome message."""
        welcome = (
            f"Welcome to {Config.APP_NAME} v{Config.APP_VERSION}\n"
            f"Developed by {Config.DEVELOPER}\n"
            f"{'=' * 55}\n\n"
            f"I'm your Advanced Unified Reasoning Assistant.\n"
            f"Type 'help' to see what I can do, or just start chatting!\n\n"
            f"Quick Tips:\n"
            f"  * Ctrl+L to clear chat\n"
            f"  * Ctrl+T to cycle themes\n"
            f"  * Ctrl+Q to quit\n"
            f"  * Shift+Enter for new line in input\n"
        )
        self._append_system_message(welcome)
    
    def _append_message(self, sender, message, tag="message"):
        """Append a message to the chat display."""
        self.chat_display.configure(state=tk.NORMAL)
        
        timestamp = datetime.datetime.now().strftime("%H:%M")
        
        if sender == "You":
            self.chat_display.insert(tk.END, f"\n [{timestamp}] ", "timestamp")
            self.chat_display.insert(tk.END, f"{sender}:", "user_name")
        else:
            self.chat_display.insert(tk.END, f"\n [{timestamp}] ", "timestamp")
            self.chat_display.insert(tk.END, f"{sender}:", "bot_name")
        
        self.chat_display.insert(tk.END, f"\n{message}\n", tag)
        
        self.chat_display.configure(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def _append_system_message(self, message):
        """Append a system message."""
        self.chat_display.configure(state=tk.NORMAL)
        self.chat_display.insert(tk.END, f"\n{message}\n", "system")
        self.chat_display.configure(state=tk.DISABLED)
        self.chat_display.see(tk.END)
    
    def _on_enter(self, event):
        """Handle Enter key press."""
        if not event.state & 0x1:  # Not Shift+Enter
            self._send_message()
            return "break"
    
    def _send_message(self):
        """Process and send user message."""
        user_input = self.input_field.get("1.0", tk.END).strip()
        if not user_input or self.is_typing:
            return
        
        # Clear input
        self.input_field.delete("1.0", tk.END)
        
        # Display user message
        self._append_message("You", user_input)
        self.message_count += 1
        
        # Update status
        self._set_status("Processing...")
        self._set_typing(True)
        
        # Process in thread to not block GUI
        thread = threading.Thread(target=self._process_response, args=(user_input,), daemon=True)
        thread.start()
    
    def _process_response(self, user_input):
        """Generate and display bot response."""
        # Analyze sentiment
        sentiment = SentimentAnalyzer.analyze(user_input)
        
        # Generate response
        response = self.engine.generate_response(user_input)
        
        # Handle special commands
        if response == "__CLEAR_CHAT__":
            self.root.after(0, self._clear_chat)
            self._set_typing(False)
            self._set_status("Chat cleared")
            return
        
        if response.startswith("__THEME_CHANGE__"):
            theme_name = response.replace("__THEME_CHANGE__", "")
            theme = Themes.ALL_THEMES.get(theme_name, Themes.DARK)
            self.root.after(0, lambda: self._apply_theme(theme))
            response = f"Theme changed to '{theme_name}'! Looking good!"
        
        # Simulate typing delay
        delay = min(len(response) * 0.01, 1.5)
        time.sleep(max(0.3, delay))
        
        # Display response
        self.root.after(0, lambda: self._append_message(Config.APP_NAME, response))
        
        # Store in memory
        self.memory.add_exchange(user_input, response, sentiment)
        
        # Update status
        mood = SentimentAnalyzer.get_mood(sentiment)
        self.root.after(0, lambda: self._set_status(
            f"Messages: {self.message_count} | Sentiment: {mood} | Session: {self.memory.get_session_duration()}"
        ))
        self.root.after(0, lambda: self._set_typing(False))
    
    def _quick_action(self, command):
        """Execute a quick action from sidebar."""
        self.input_field.delete("1.0", tk.END)
        self.input_field.insert("1.0", command)
        self._send_message()
    
    def _cycle_theme(self):
        """Cycle through available themes."""
        theme_names = list(Themes.ALL_THEMES.keys())
        current_name = self.current_theme["name"].lower()
        
        try:
            idx = theme_names.index(current_name)
            next_idx = (idx + 1) % len(theme_names)
        except ValueError:
            next_idx = 0
        
        next_theme = Themes.ALL_THEMES[theme_names[next_idx]]
        self._apply_theme(next_theme)
        self._set_status(f"Theme: {next_theme['name']}")
    
    def _clear_chat(self):
        """Clear the chat display."""
        self.chat_display.configure(state=tk.NORMAL)
        self.chat_display.delete("1.0", tk.END)
        self.chat_display.configure(state=tk.DISABLED)
        self._show_welcome()
        self._set_status("Chat cleared")
    
    def _export_chat(self):
        """Export chat history to file."""
        try:
            filepath = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
                title="Export Chat History",
                initialfile=f"aura_chat_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            )
            if filepath:
                content = self.chat_display.get("1.0", tk.END)
                with open(filepath, 'w') as f:
                    f.write(f"{'=' * 60}\n")
                    f.write(f"  {Config.APP_NAME} Chat Export\n")
                    f.write(f"  Exported: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write(f"  Developer: {Config.DEVELOPER}\n")
                    f.write(f"{'=' * 60}\n\n")
                    f.write(content)
                self._set_status(f"Chat exported to: {filepath}")
        except Exception as e:
            self._set_status(f"Export failed: {str(e)}")
    
    def _set_status(self, text):
        """Update status bar text."""
        self.status_label.configure(text=f"  {text}")
    
    def _set_typing(self, typing):
        """Set typing indicator."""
        self.is_typing = typing
        if typing:
            self.typing_indicator.configure(text=f"{Config.APP_NAME} is thinking...")
        else:
            self.typing_indicator.configure(text="")
    
    def _btn_hover(self, btn, entering):
        """Handle button hover effect."""
        if entering:
            btn.configure(bg=self.current_theme["highlight"])
        else:
            btn.configure(bg=self.current_theme["bg_secondary"])
    
    def _on_close(self):
        """Handle window close."""
        self.memory._save()
        self.root.destroy()
    
    def run(self):
        """Start the application."""
        # Center window on screen
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() - Config.WINDOW_WIDTH) // 2
        y = (self.root.winfo_screenheight() - Config.WINDOW_HEIGHT) // 2
        self.root.geometry(f"+{x}+{y}")
        
        # Focus input
        self.input_field.focus_set()
        
        # Run
        self.root.mainloop()


# =============================================================================
# MAIN ENTRY POINT
# =============================================================================

def main():
    """Main entry point for Aura."""
    print(f"""
    {'=' * 55}
      {Config.APP_NAME} v{Config.APP_VERSION}
      Advanced Unified Reasoning Assistant
      Developed by {Config.DEVELOPER}
    {'=' * 55}
    
    Starting GUI...
    """)
    
    app = AuraGUI()
    app.run()


if __name__ == "__main__":
    main()
