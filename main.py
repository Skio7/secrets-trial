from fastapi import FastAPI

import os
 
app = FastAPI(title="Secrets Test App")
 
@app.get("/")

def root():

    return {"status": "running", "message": "Secrets Test App is live"}
 
@app.get("/health")

def health():

    return {"status": "healthy"}
 
@app.get("/env")

def show_env():

    """Show all environment variables (for testing secrets injection)."""

    system_prefixes = ("PATH", "HOME", "USER", "SHELL", "LANG", "TERM", "HOSTNAME", "PWD", "SHLVL", "_", "PYTHON", "VIRTUAL", "PIP", "NIX")

    user_env = {}

    for key, value in sorted(os.environ.items()):

        if not key.startswith(system_prefixes):

            masked = value[:3] + "***" if len(value) > 3 else "***"

            user_env[key] = masked

    return {"env_count": len(user_env), "env_vars": user_env}
 
@app.get("/secret/{key}")

def get_secret(key: str):

    """Check if a specific secret key exists and show masked value."""

    value = os.environ.get(key)

    if value is None:

        return {"key": key, "exists": False, "value": None}

    masked = value[:3] + "***" if len(value) > 3 else "***"

    return {"key": key, "exists": True, "value_masked": masked, "length": len(value)}

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))

 
 
