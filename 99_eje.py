# Solución ejercicio 99: Clase que implementa simple scheduler basado en tiempo simulado
import time, heapq
class Scheduler:
    def __init__(self): self._heap=[]
    def schedule(self, when, fn): heapq.heappush(self._heap,(when,fn))
    def run_due(self, now):
        res=[]
        while self._heap and self._heap[0][0] <= now:
            res.append(heapq.heappop(self._heap)[1]())
        return res

if __name__ == '__main__':
    s = Scheduler(); s.schedule(0, lambda: 'run'); print(s.run_due(0))
