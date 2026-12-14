class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #hash mapa zliczająca ilość wystąpień 
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        #stos dla kluczy 
        heap = []
        for num in count.keys():
            # na dół stosu dajemy największą liczbę wystąpień
            heapq.heappush(heap, (count[num], num))
            #jeżeli stos jest większy niż k to pozbywamy się najmniejszej liczby wystąpień (ostatnio dodanego elementu)
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []
        while len(res) < k:
            res.append(heapq.heappop(heap)[1])
        
        return res
            