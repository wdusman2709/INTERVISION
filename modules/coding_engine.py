import ast

def inspect_python(source):
    """Syntax-check Python only; deliberately does not execute untrusted code."""
    try:
        tree=ast.parse(source)
        return {"valid":True,"message":"Python syntax is valid.","functions":sum(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) for n in ast.walk(tree)),"classes":sum(isinstance(n,ast.ClassDef) for n in ast.walk(tree))}
    except SyntaxError as exc:
        return {"valid":False,"message":f"Line {exc.lineno}: {exc.msg}","functions":0,"classes":0}
