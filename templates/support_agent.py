"""Support agent with intent routing."""
INTENTS={"refund":"Ask order id, then escalate to billing.","login":"Send password-reset steps.","price":"Share pricing page, never invent prices."}
def reply(msg):
    for k,v in INTENTS.items():
        if k in msg.lower(): return v
    return "Thanks! A human will reply soon."
if __name__=="__main__": print(reply("I need a refund"))
