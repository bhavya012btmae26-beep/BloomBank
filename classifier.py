import math
import re
from collections import Counter, defaultdict


def tokens(description, amount):
    words = re.findall(r"[a-z]+", description.lower())
    words.append("__income__" if amount > 0 else "__spend__")
    return words


class NaiveBayes:
    def __init__(self):
        self.class_counts = Counter()
        self.word_counts = defaultdict(Counter)
        self.vocab = set()

    def train(self, rows):
        """rows: a list of (description, amount, category)."""
        for description, amount, category in rows:
            self.class_counts[category] += 1
            for word in tokens(description, amount):
                self.word_counts[category][word] += 1
                self.vocab.add(word)

    def predict(self, description, amount):
        total = sum(self.class_counts.values())
        best, best_score = "Other", float("-inf")
        for category, count in self.class_counts.items():
            score = math.log(count / total)
            denominator = sum(self.word_counts[category].values()) + len(self.vocab)
            for word in tokens(description, amount):
                if word in self.vocab:  # ignore words never seen in training
                    score += math.log((self.word_counts[category][word] + 1) / denominator)
            if score > best_score:
                best, best_score = category, score
        return best