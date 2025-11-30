DEF_STATE = {
    "A": [],
    "B": [],
    "C": [],
}

def hanoi_towers(n):
    DEF_STATE["A"] = [i for i in range(n, 0, -1)]
    
    print("Initial state:")
    print(DEF_STATE)
    def move_disk(source, target):
        disk = DEF_STATE[source].pop()
        DEF_STATE[target].append(disk)
        print(f"Move disk {disk} from {source} to {target}")
        print(DEF_STATE)
    
    def move_tower(n, source, target, auxiliary):
        if n == 1:
            move_disk(source, target)
        else:
            move_tower(n - 1, source, auxiliary, target)
            move_disk(source, target)
            move_tower(n - 1, auxiliary, target, source)
            
    move_tower(n, "A", "C", "B")
    
    return DEF_STATE

hanoi_towers(4)
print("Final state:")
print(DEF_STATE)