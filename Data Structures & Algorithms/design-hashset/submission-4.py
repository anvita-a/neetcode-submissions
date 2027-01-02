

class MyHashSet:

    def __init__(self):
        self.hashmap = [[] for i in range(1000001)]
        

    def add(self, key: int) -> None:
        if key not in self.hashmap[key]:
            self.hashmap[key].append(key)
            
        
        

    def remove(self, key: int) -> None:
        if key in self.hashmap[key]:
            self.hashmap[key].pop()
            

        

    def contains(self, key: int) -> bool:
        if key in self.hashmap[key]:
            return True
        
        return False
        

        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)