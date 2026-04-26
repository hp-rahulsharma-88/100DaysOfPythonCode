enemies = 22

def increase_enemies():
    global enemies
    enemies += 1 # Now change the value of global variable now
    print(f"Local {enemies}")

increase_enemies()
print(f"Global {enemies}")