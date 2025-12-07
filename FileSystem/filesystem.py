from typing import Dict, Optional, List

class Node:
    def __init__(self, name: str, parent: Optional["Node"] = None):
        self.name = name
        self.parent = parent
        self.children: Dict[str, Node] = {}

    def get_path_segments(self):
        node = self

        segs = []
        while node.parent is not None:
            segs.append(node.name)
            node = node.parent
        
        segs.reverse()

        return segs



class FileSystem:
    def __init__(self):
        self.root = Node("")
        self.cwd = self.root

    def _split(self, path: str) -> List[str]:
        # filter out empty segments caused by '//' and ignore leading/trailing '/'
        return [seg for seg in path.split("/") if seg != ""]

    def pwd(self):
        if self.cwd == self.root:
            return "/"
        
        segs = self.cwd.get_path_segments()

        return "/" + "/".join(segs)

    def mkdir(self, path: str):
        cwd = self.cwd

        if path == "/":
            return
        node = self.root if path.startswith("/") else self.cwd

        for seg in self._split(path):
            if seg == ".":
                continue
            if seg == "..":
                node = node.parent if node.parent is not None else node
                continue
            # create child if missing
            if seg not in node.children:
                node.children[seg] = Node(seg, parent=node)
            node = node.children[seg]
    def _resolve(self, node, segs, idx):
        if idx == len(segs):
            return node

        seg = segs[idx]

        if seg == ".":
            return self._resolve(node, segs, idx + 1)

        if seg == "..":
            parent = node.parent if node.parent else node
            return self._resolve(parent, segs, idx + 1)

        if seg == "*":
            for child in sorted(node.children.values(), key=lambda x: x.name):
                res = self._resolve(child, segs, idx + 1)
                if res:
                    return res
            return None

        # normal
        if seg not in node.children:
            return None
        return self._resolve(node.children[seg], segs, idx + 1)

    def cd(self, path):
        base = self.root if path.startswith("/") else self.cwd
        segs = self._split(path)
        node = self._resolve(base, segs, 0)
        if node:
            self.cwd = node
            return True
        return False

        
fs = FileSystem()
fs.mkdir("/a/b1/c")
fs.mkdir("/a/b2/d")
fs.mkdir("x/y")          

print(fs.pwd())          
ok = fs.cd("/a/*/c")     
print(ok, fs.pwd())      

fs.cd("..")              
print(fs.pwd())          

ok = fs.cd("/a/*/d")     
print(ok, fs.pwd())      

fs.cd("/")               
fs.cd("x/*")             
print(fs.pwd())          
