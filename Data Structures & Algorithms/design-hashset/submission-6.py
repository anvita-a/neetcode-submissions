

class MyHashSet:

    def __init__(self):
        self.hashmap = [-1 for i in range(1000001)]
        

    def add(self, key: int) -> None:
        if key != self.hashmap[key]:
            self.hashmap[key] = key
            
        
        

    def remove(self, key: int) -> None:
        if key == self.hashmap[key]:
            self.hashmap[key] = -1
            

        

    def contains(self, key: int) -> bool:
        if key == self.hashmap[key]:
            return True
        
        return False
        

        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)