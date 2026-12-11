class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adjList = {c:set() for w in words for c in w}

        for i in range(len(words)-1):
            w1, w2 = words[i], words[i+1]
            minLen = min(len(w1), len(w2))

            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""

            for j in range(minLen):
                if w1[j] != w2[j]:
                    adjList[w1[j]].add(w2[j])
                    break
            
        visit = {} # False=visited True=visited & current path
        result = []

        def dfs(c):
            if c in visit:
                return visit[c]

            visit[c] = True

            for neighbor in adjList[c]:
                if dfs(neighbor):
                    return True

            result.append(c)
            visit[c] = False

        for c in adjList:
            if dfs(c):
                return ""

        return "".join(result[::-1])
