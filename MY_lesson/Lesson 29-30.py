# Multiple Decorator

def (func):
    def wrapper():
        print("")
        func()
    return wrapper

def salom_ber(ism):
    return f"salom {ism}"

print(salom_ber('hasan'))

# def uppercase_decorator():
