"""Research agent: plan -> search notes -> summarize (demo, no key needed)."""
def run(topic):
    steps=[f"Define question: {topic}","Collect sources","Compare claims","Write summary with citations"]
    return "\n".join(f"{i+1}. {s}" for i,s in enumerate(steps))
if __name__=="__main__": print(run("AI agents"))
