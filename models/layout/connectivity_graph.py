"""Explicit layout connectivity graph; geometric proximity is not connectivity."""
def build_connectivity(nodes,edges):
    names=[n["name"] for n in nodes]
    if len(names)!=len(set(names)): raise ValueError("node names must be unique")
    known=set(names); normalized=[]
    for e in edges:
        a,b=e["a"],e["b"]
        if a not in known or b not in known: raise ValueError("edge references unknown node")
        if a==b: raise ValueError("self-connection is not allowed")
        normalized.append({"a":a,"b":b,"net":e.get("net","")})
    return {"nodes":nodes,"edges":normalized,"node_count":len(nodes),"edge_count":len(normalized),
            "connectivity_source":"explicit_edges"}
def connected_components(graph):
    adj={n["name"]:set() for n in graph["nodes"]}
    for e in graph["edges"]: adj[e["a"]].add(e["b"]); adj[e["b"]].add(e["a"])
    seen=set(); components=[]
    for node in adj:
        if node in seen: continue
        todo=[node]; seen.add(node); comp=[]
        while todo:
            cur=todo.pop(); comp.append(cur)
            for nxt in adj[cur]:
                if nxt not in seen: seen.add(nxt); todo.append(nxt)
        components.append(sorted(comp))
    return components
