# Difficulty: Hard
"""
LeetCode Problem 127: Word Ladder

A transformation sequence from word beginWord to word endWord using a dictionary wordList 
is a sequence of words beginWord -> s1 -> s2 -> ... -> sk such that:
- Every adjacent pair of words differs by a single letter.
- Every si for 1 <= i <= k is in wordList. Note that beginWord does not need to be in wordList.
- sk == endWord

Given two words, beginWord and endWord, and a dictionary wordList, return the length of 
the shortest transformation sequence from beginWord to endWord, or 0 if no such sequence exists.
"""

class Solution(object):
    def ladderLength(self, beginWord, endWord, wordList):
        """
        :type beginWord: str
        :type endWord: str
        :type wordList: List[str]
        :rtype: int
        """
        d = {}
        for word in wordList:
            for i in range(len(word)):
                s = word[:i] + "_" + word[i+1:]
                if s in d:
                    d[s].append(word)
                else:
                    d[s] = [word]
        
        queue, visited = [], set()
        queue.append((beginWord, 1))
        while queue:
            word, steps = queue.pop(0)
            if word not in visited:
                visited.add(word)

                if word == endWord:
                    return steps
                else:
                    for index in range(len(word)):
                        s = word[:index] + "_" + word[index+1:]
                        neigh_words = []
                        if s in d:
                            neigh_words = d[s]

                        for neigh in neigh_words:
                            if neigh not in visited:
                                queue.append((neigh, steps+1))
        return 0