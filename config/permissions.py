ROLES = {"owner": {"*"}, "admin": {"read", "write", "manage_members"}, "member": {"read", "write"}, "viewer": {"read"}}
def allowed(role: str, permission: str) -> bool:
    return permission in ROLES.get(role, set()) or "*" in ROLES.get(role, set())
