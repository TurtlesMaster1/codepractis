class Solution:
    def sortTheStudents(self, score: List[List[int]], k: int) -> List[List[int]]:
        scores = []
        scridx = []
        idx = 0

        for x in score:
            scores.append(x[k])
            scridx.append(idx)
            idx += 1

        arr = scores
        n = len(arr)

        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    scridx[j], scridx[j + 1] = scridx[j + 1], scridx[j]

        final = []

        for x in range(len(scridx)):
            final = [score[scridx[x]]] + final

        return final