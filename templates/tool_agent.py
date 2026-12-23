"""Tool-calling agent skeleton with safe allow-list."""
TOOLS={"add":lambda a,b:a+b,"upper":lambda s:s.upper()}
def call(name,*args):
    if name not in TOOLS: raise ValueError("tool not allowed")
    return TOOLS[name](*args)
if __name__=="__main__": print(call("add",2,3))
